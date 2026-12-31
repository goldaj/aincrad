"""Reproducible, hash-pinned Blender CPU geometry preflight; never a Godot visual verdict."""
import argparse,hashlib,json,math,os,pathlib,re,subprocess
P=pathlib.Path
SCHEMA='aincrad.cpu-preview/1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def safe_tag(s):return isinstance(s,str) and re.fullmatch('[a-z0-9][a-z0-9_-]{0,80}',s) is not None
def under(root,name):
 p=P(name)
 if p.is_absolute() or '..' in p.parts:raise ValueError('unsafe path')
 q=(root/p).resolve(strict=True)
 if not q.is_relative_to(root) or not q.is_file():raise ValueError('outside source directory')
 return q
def arrival(d,fov=68.0):
 # Godot interieurs_001.entrer/point_issue/axe_interieur + marche.placer/_recaler_vue.
 # Nominal initial frame, before physics settling. Not replay of a specific measured player's camera.
 a=d.get('ancre',[0,0,0]);n=d.get('normale',[0,1]);recul=float(d.get('accueil',2.29))
 yaw=math.atan2(n[0],n[1])+float(d.get('orientation_accueil',0));pitch=float(d.get('regard',-.048))
 eye=[a[0]-n[0]*recul,a[1]+.082+1.67,a[2]-n[1]*recul]
 dvec=[-math.sin(yaw)*math.cos(pitch),math.sin(pitch),-math.cos(yaw)*math.cos(pitch)]
 target=[v+5*w for v,w in zip(eye,dvec)]
 return [*eye,*target,float(fov),0]
def verify_entry(root,e):
 if not safe_tag(e['tag']) or not re.fullmatch('[0-9a-f]{40}',e['commit']):raise ValueError('bad tag/ref')
 glb=under(root,e['glb']);plan=under(root,e['plan'])
 if sha(glb)!=e['glb_sha256'] or sha(plan)!=e['plan_sha256']:raise ValueError('source SHA mismatch')
 d=json.loads(plan.read_bytes())
 if d.get('format')!='aincrad.interieur/1' or d.get('id')!=e['id']:raise ValueError('plan identity mismatch')
 views={}
 for name,v in e['views'].items():
  if not safe_tag(name.lower()):raise ValueError('bad view name')
  if v=='arrival':views[name]=arrival(d)
  elif isinstance(v,str):views[name]=d['vues'][v]
  else:views[name]=v
  if len(views[name])!=8 or not all(isinstance(x,(int,float)) and math.isfinite(x) for x in views[name]):raise ValueError('invalid camera')
 if not views:raise ValueError('no views')
 return glb,plan,views
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--manifest',type=P,required=True);p.add_argument('--source',type=P,required=True);p.add_argument('--out',type=P,required=True);p.add_argument('--mode',choices=('fast','detail'),default='fast');p.add_argument('--threads',type=int,default=6);p.add_argument('--seed',type=int,default=42);p.add_argument('--rays-only',action='store_true');p.add_argument('--lighting',choices=('jour_neutre','soir_proxy'),default='jour_neutre');p.add_argument('--blender',default='blender');a=p.parse_args()
 root=a.source.resolve(strict=True);out=a.out.resolve();assert not out.exists() and not out.is_relative_to(root) and 1<=a.threads<=8
 m=json.loads(a.manifest.read_bytes());assert m['format']==SCHEMA and m['entries'] and len(m['entries'])<=128
 assert len({e['tag'] for e in m['entries']})==len(m['entries'])
 out.mkdir();w,h,samples=(480,270,8) if a.mode=='fast' else (640,360,32)
 for e in m['entries']:
  glb,plan,views=verify_entry(root,e);dst=out/e['tag'];dst.mkdir()
  camera=dst/'cameras.json';camera.write_text(json.dumps(views,indent=2))
  env=os.environ.copy();env.update(A1_RENDER_W=str(w),A1_RENDER_H=str(h),A1_RENDER_SAMPLES=str(samples),A1_RENDER_THREADS=str(a.threads),A1_RENDER_SEED=str(a.seed),A1_ARTIST_LIGHT=a.lighting,A1_RAYS_ONLY='1' if a.rays_only else '0')
  q=subprocess.run([a.blender,'--background','--factory-startup','--threads',str(a.threads),'--python-exit-code','17','--python',str(P(__file__).with_name('render_cpu_preflight.py')),'--',str(glb),str(plan),str(dst),e['tag'],'--poses='+str(camera),*views],env=env,capture_output=True,timeout=180*len(views))
  (dst/'render.log').write_bytes(q.stdout+q.stderr)
  if q.returncode:raise RuntimeError('render failed: '+e['tag'])
  r=json.loads((dst/(e['tag']+'.json')).read_text())
  assert r['lighting_proxy']['mode']==a.lighting and r['lighting_proxy']['plan_lights_unchanged'] is True
  assert r['lighting_proxy']['world_strength']==(.55 if a.lighting=='jour_neutre' else .12) and r['lighting_proxy']['camera_fill_w']==(75 if a.lighting=='jour_neutre' else 17)
  assert r['series_transform_verified']==r['visible_instances'] and r['max_native_transform_error_m']<2e-5, 'unverified native series transforms'
  assert r['plan_sha256']==e['plan_sha256'] and r['glb_sha256']==e['glb_sha256'] and r['resolution']==[w,h] and r['samples']==samples and r['device']=='Cycles CPU'
  assert [x['name'] for x in r['views']]==list(views)
  for v in r['views']:
   assert v['plan_pose']==views[v['name']]
   if a.rays_only:
    rd=v['ray_diagnostic'];assert len(rd['rays'])==25 and sum(rd['mesh_hits'].values())==25
   else:assert sha(under(dst,v['image']))==v['sha256']
  print(e['tag'],len(r['views']),('rays-only' if a.rays_only else round(sum(v['seconds'] for v in r['views']),3)),flush=True)
if __name__=='__main__':main()
