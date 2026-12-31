"""Prototype hors jeu : cache adressé par contenu pour banque native Blender.
Accept trusted local recipes only. No network, no runtime remote code, no
automatic user approval. Blender build worker can precompute/reuse entries;
Godot consumers without Blender need prebuilt distributed packs (out of scope).
"""
from pathlib import Path
import argparse,hashlib,json,os,re,shutil,subprocess,tempfile,time,struct,sys,platform

VERSION=1

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()

def canonical(x):return json.dumps(x,ensure_ascii=True,allow_nan=False,sort_keys=True,separators=(',',':')).encode('ascii')
def atomic_json(path,data):
 tmp=path.with_suffix('.tmp');tmp.write_bytes(canonical(data)+b'\n');os.replace(tmp,path)

def dependency_manifest(source,toolkit,recipe,blueprint,blender,threads):
 # Narrow to project-native dependency families, not whole checkout or secret paths.
 # Including all modules here is deliberately conservative; unrelated changes can
 # invalidate caches but cannot silently reuse assets built by a different codebase.
 records={}
 for rel in ('outils/plateau','outils/horunka','outils/atelier3d'):
  for p in sorted((source/rel).glob('*.py')):
   records['source/'+p.relative_to(source).as_posix()]=sha(p)
 for n in ('architecture','botanique','campagne','feuillage','prairie','ramures'):
  p=source/'jeu/art'/f'{n}.png';records['source/'+p.relative_to(source).as_posix()]=sha(p)
 for rel in ('jeu/monde/quartier.json','jeu/monde/bati.json','jeu/monde/bati.bin','outils/atelier3d/revision.json'):
  p=source/rel
  if p.is_file():records['source/'+rel]=sha(p)
 for rel in ('tools/game-development/scene-3d/scene_assets.py',):records['toolkit/'+rel]=sha(toolkit/rel)
 records['recipe/'+recipe.name]=sha(recipe);records['blueprint/'+blueprint.name]=sha(blueprint)
 version=subprocess.check_output([blender,'--version'],text=True,timeout=12).strip()
 return dict(cache_format=VERSION,worker=version,platform=platform.system()+'-'+platform.machine(),cache_tool=sha(Path(__file__)),threads=threads,dependencies=records)

def native_outputs(root,cle,scene):
 # Enumerate only outputs this exact recipe may publish.
 p=root/'jeu/art/interieurs_001';out=[root/'jeu/monde/interieurs_001_additions'/f'{cle}.json',root/'sources/plateau'/f'{scene}.blend',p/f'{cle}.glb']
 secondary=p/f'{cle}_series.glb'
 if secondary.exists():out.append(secondary)
 for r in out:
  if not r.is_file():raise ValueError(f'Native output missing: {r.name}')
 return {r.relative_to(root).as_posix():dict(sha256=sha(r),size=r.stat().st_size)for r in out}

def glb_content(path,require_appuis=True):
 with path.open('rb') as f:
  magic,ver,length=struct.unpack('<4sII',f.read(12));assert magic==b'glTF' and ver==2 and length==path.stat().st_size
  ln,kind=struct.unpack('<I4s',f.read(8));assert kind==b'JSON';g=json.loads(f.read(ln))
  ln,kind=struct.unpack('<I4s',f.read(8));assert kind==b'BIN\0';bin_data=f.read(ln);assert len(bin_data)==ln and f.read()==b''
 # Include raw accessors, views, geometry, instance transforms and material
 # references in the fingerprint. Ignore file metadata only (generator string).
 relevant={k:g[k] for k in ('scene','scenes','nodes','meshes','accessors','bufferViews','materials','buffers','extensionsUsed') if k in g}
 def access(i):
  a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];return [a,v,hashlib.sha256(bin_data[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]).hexdigest()]
 collision=[]
 for m in g['meshes']:
  if m.get('name','').startswith('Appuis'):
   for p in m['primitives']:
    collision.append({'name':m['name'],'mode':p.get('mode',4),'indices':access(p['indices']),'POSITION':access(p['attributes']['POSITION'])})
 if not collision and require_appuis:raise ValueError('Missing Appuis mesh')
 return dict(geometry=hashlib.sha256(canonical(relevant)+bin_data).hexdigest(),appuis=hashlib.sha256(canonical(collision)).hexdigest(),meshes=len(g['meshes']))

def plan_content(path):
 p=json.loads(path.read_text(encoding='utf-8'));return {k:hashlib.sha256(canonical(p[k])).hexdigest() for k in ('seuil','dehors','pieces','murs','piliers','volees','stations','series')}

def parity(root,ref,cle,scene):
 glb=Path('jeu/art/interieurs_001')/f'{cle}.glb';plan=Path('jeu/monde/interieurs_001_additions')/f'{cle}.json';a,b=glb_content(root/glb),glb_content(ref/glb);p,q=plan_content(root/plan),plan_content(ref/plan)
 res=dict(glb_bytes=sha(root/glb)==sha(ref/glb),plan_bytes=sha(root/plan)==sha(ref/plan),geometry=a['geometry']==b['geometry'],appuis=a['appuis']==b['appuis'],collision_plan=p==q,geometry_digest=a['geometry'],appuis_digest=a['appuis'],meshes=a['meshes'])
 if not all(res[k] for k in ('glb_bytes','plan_bytes','geometry','appuis','collision_plan')):raise ValueError(f'Parity mismatch: {res}')
 secondary=glb.with_name(f'{cle}_series.glb');present=[(x/secondary).is_file() for x in (root,ref)]
 if present[0]!=present[1]:raise ValueError('Secondary bank presence mismatch')
 res['secondary_present']=present[0]
 if present[0]:
  a2,b2=(glb_content(x/secondary,require_appuis=False) for x in (root,ref));res['secondary_bytes']=sha(root/secondary)==sha(ref/secondary);res['secondary_geometry']=a2['geometry']==b2['geometry'];res['secondary_appuis']=a2['appuis']==b2['appuis'];res['secondary_geometry_digest']=a2['geometry'];res['secondary_meshes']=a2['meshes']
  if not all(res[k] for k in ('secondary_bytes','secondary_geometry','secondary_appuis')):raise ValueError(f'Secondary bank parity mismatch: {res}')
 return res

def git_root(path):
 for p in (path,*path.parents):
  if (p/'.git').exists():return p
 return None

def validate_cache_location(cache,source,toolkit,recipe):
 roots={source,toolkit,recipe.parent}
 roots.update(x for x in (git_root(p) for p in list(roots)) if x is not None)
 if any(cache==r or cache.is_relative_to(r) or r.is_relative_to(cache) for r in roots):raise ValueError('Cache must be outside source, recipe, toolkit and Git trees')

def get_cached(args):
 source=args.source.resolve(strict=True);toolkit=args.toolkit.resolve(strict=True);recipe=args.recipe.resolve(strict=True);blueprint=args.blueprint.resolve(strict=True);cache=args.cache.resolve()
 if not re.fullmatch(r'e[0-9]{5}|[rl][0-9]{4}',args.cle) or not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{2,63}',args.scene) or not args.scene.lower().endswith(args.cle):raise ValueError('Invalid native ID')
 validate_cache_location(cache,source,toolkit,recipe)
 if blueprint.parent!=recipe.parent or blueprint.name!=f'{args.cle}_blueprint.json':raise ValueError('Recipe blueprint must be its explicit reviewed sibling')
 total_start=time.perf_counter();manifest=dependency_manifest(source,toolkit,recipe,blueprint,args.blender,args.threads);manifest.update(cle=args.cle,scene=args.scene)
 key=hashlib.sha256(canonical(manifest)).hexdigest();cache.mkdir(parents=True,exist_ok=True);target=cache/key;start=time.perf_counter();key_seconds=start-total_start;status='hit'
 if target.exists():
  evidence=json.loads((target/'cache-manifest.json').read_text(encoding='ascii'))
  if evidence['input']!=manifest or evidence['outputs']!=native_outputs(target,args.cle,args.scene):raise ValueError('Cache entry failed integrity check; do not silently reuse or delete')
 else:
  status='miss';lock=cache/(key+'.lock')
  try:lock.mkdir()
  except FileExistsError:raise RuntimeError('Matching cache build is already in progress; wait for lock owner')
  tmp=Path(tempfile.mkdtemp(prefix=key+'.partial.',dir=cache));log=tmp/'build.log'
  try:
   src_py=source/'outils/plateau';export=src_py/'export_interieur_additif.py';cmd=[args.blender,'--background','--factory-startup','--threads',str(args.threads),'--python-exit-code','1','--python-expr',f'import sys;sys.path.insert(0,{str(src_py)!r})','--python',str(export),'--',str(tmp),'--recette',str(recipe)]
   env=dict(os.environ,AGENT_TOOLKIT=str(toolkit));build_start=time.perf_counter()
   with log.open('wb') as f:subprocess.run(cmd,env=env,stdout=f,stderr=subprocess.STDOUT,check=True,timeout=args.timeout)
   output=native_outputs(tmp,args.cle,args.scene);elapsed=time.perf_counter()-build_start
   # Exit code, independent plan address validation, native surfaces, door and
   # stair probes are enforced inside exporter. Capture result, not a QA verdict.
   summary_line=next(x for x in log.read_text(encoding='utf-8',errors='replace').splitlines() if x.startswith('BILAN_INTERIEUR_ADDITIF '));summary=json.loads(summary_line.split(' ',1)[1])
   # Re-read every input after compilation: refuse publication under a stale key.
   final_manifest=dependency_manifest(source,toolkit,recipe,blueprint,args.blender,args.threads);final_manifest.update(cle=args.cle,scene=args.scene)
   if final_manifest!=manifest:raise RuntimeError('Source inputs changed during build; cache entry not published')
   evidence=dict(input=manifest,outputs=output,build_seconds=elapsed,export_summary=summary);atomic_json(tmp/'cache-manifest.json',evidence)
   if target.exists():raise RuntimeError('Another writer installed cache while lock held; no overwrite')
   os.rename(tmp,target)
  except Exception:
   print(f'Build failed, retained diagnostic partial directory {tmp.name}',file=sys.stderr);raise
  finally:lock.rmdir()
 result=dict(status=status,key=key,lookup_or_build_seconds=time.perf_counter()-start,build_seconds=evidence['build_seconds'],bytes=sum(x['size'] for x in evidence['outputs'].values()),summary=evidence['export_summary'])
 if args.reference:result['parity']=parity(target,args.reference.resolve(strict=True),args.cle,args.scene)
 result['key_seconds']=key_seconds;result['end_to_end_seconds']=time.perf_counter()-total_start
 return result

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,required=True);p.add_argument('--toolkit',type=Path,required=True);p.add_argument('--recipe',type=Path,required=True);p.add_argument('--blueprint',type=Path,required=True);p.add_argument('--cache',type=Path,required=True);p.add_argument('--reference',type=Path);p.add_argument('--cle',required=True);p.add_argument('--scene',required=True);p.add_argument('--blender',default='blender');p.add_argument('--threads',type=int,default=2);p.add_argument('--timeout',type=int,default=120)
 print(json.dumps(get_cached(p.parse_args()),ensure_ascii=False,sort_keys=True))
if __name__=='__main__':main()
