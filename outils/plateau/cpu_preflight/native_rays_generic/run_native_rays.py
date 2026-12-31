"""Standalone native physics ray diagnostic, not graphical/gameplay QA."""
import argparse,hashlib,json,math,shutil,subprocess
from pathlib import Path
P=Path

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def compare(native,proxy,tol=.001):
 if not math.isfinite(tol) or tol<=0:raise ValueError("invalid distance tolerance")
 for key,nk in [('glb_sha256','glb_sha256'),('plan_sha256','plan_sha256'),('visible_lots','lots'),('visible_instances','instances'),('visible_triangles_instanced','triangles')]:
  if proxy[key]!=native[nk]:raise ValueError(f'geometry/source mismatch {key}')
 vs={x['name']:x for x in proxy['views']}; ns={x['name']:x for x in native['views']}
 if len(vs)!=len(proxy['views']) or len(ns)!=len(native['views']) or vs.keys()!=ns.keys():raise ValueError('view sets mismatch')
 differences=[];num=match=within=0;maxnorm=0
 for name,v in ns.items():
  w=vs[name]
  if len(v['plan_pose'])!=len(w['plan_pose']) or any(abs(a-b)>1e-12 for a,b in zip(v['plan_pose'],w['plan_pose'])):raise ValueError('pose mismatch')
  if len(v['rays'])!=25 or len(w['ray_diagnostic']['rays'])!=25:raise ValueError('ray count mismatch')
  for x,y in zip(v['rays'],w['ray_diagnostic']['rays']):
   if x['sample']!=y['sample']:raise ValueError('ray order mismatch')
   num+=1
   equal=x['mesh']==y['mesh']
   match+=equal
   dx,dy=x['distance_m'],y['distance_m']
   for row,val in ((x,dx),(y,dy)):
    if (row['mesh'] is None)!=(val is None) or val is not None and (not isinstance(val,(float,int)) or not math.isfinite(val) or val<0 or val>200.001):raise ValueError('invalid native/proxy ray')
   err=abs(dx-dy) if dx is not None and dy is not None else (0 if dx is None and dy is None else None)
   if equal and err is not None and err<tol:within+=1;maxnorm=max(maxnorm,err)
   else:differences.append({'view':name,'native':x,'proxy':y,'distance_error_m':err})
 return {'ray_count':num,'same_first_mesh':match,'same_mesh_and_distance_under_tolerance':within,'tolerance_m':tol,'max_in_tolerance_error_m':maxnorm,'differences':differences}

def run(glb,plan,proxyfile,out,godot='godot',exact=False):
 proxy=json.loads(proxyfile.read_text())
 if sha(glb)!=proxy['glb_sha256'] or sha(plan)!=proxy['plan_sha256']:raise ValueError('source hashes mismatch proxy')
 plan_data=json.loads(plan.read_text())
 if not proxy.get('views'):raise ValueError('no proxy views')
 cameras={}
 for v in proxy['views']:
  name=v['name'];p=v['plan_pose']
  if name in cameras or len(p) not in (7,8) or not all(isinstance(x,(int,float)) and math.isfinite(x) for x in p):raise ValueError('invalid camera')
  cameras[name]=p
 for poses in plan_data.get('series',{}).values():
  if any(len(p)!=4 or not all(isinstance(x,(int,float)) and math.isfinite(x) for x in p) for p in poses):raise ValueError('unsupported pose')
 if out.exists():raise ValueError('isolated output must not exist')
 out.mkdir(parents=True)
 here=P(__file__).parent
 shutil.copyfile(glb,out/'candidate.glb');shutil.copyfile(plan,out/'candidate.json')
 shutil.copyfile(here/'project.godot',out/'project.godot');shutil.copyfile(here/'generic_native_rays.gd',out/'generic_native_rays.gd')
 (out/'cameras.json').write_text(json.dumps(cameras))
 def native(args,log):
  r=subprocess.run([godot,'--headless','--path',str(out),*args],capture_output=True,timeout=240)
  (out/log).write_bytes(r.stdout+r.stderr);r.check_returncode()
 native(['--editor','--import'],'import.log')
 if exact:
  p=out/'candidate.glb.import';s=p.read_text()
  if 'meshes/force_disable_compression=false' not in s:raise ValueError('unexpected import settings')
  p.write_text(s.replace('meshes/force_disable_compression=false','meshes/force_disable_compression=true'))
  native(['--editor','--import'],'import-exact.log')
 native(['--script','res://generic_native_rays.gd'],'run.log')
 report=compare(json.loads((out/'native-rays.json').read_text()),proxy)
 (out/'comparison.json').write_text(json.dumps(report,indent=2));return report
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 for name in ['glb','plan','proxy','out']:p.add_argument('--'+name,type=P,required=True)
 p.add_argument('--godot',default='godot');p.add_argument('--exact',action='store_true')
 a=p.parse_args();print(json.dumps(run(a.glb,a.plan,a.proxy,a.out,a.godot,a.exact),indent=2))
