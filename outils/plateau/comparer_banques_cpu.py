"""Compare arrays dumped from generated and imported Godot meshes, full bank.
Tolerance predeclared position/UV 1e-5 m/UV, normals 1e-4, UV2 1e-6,
color 1/255+1e-6 (Godot ArrayMesh packs 8bit), tangent 1e-3. Face orientation
and multiplicity compared as reference-position equivalence classes.
"""
import argparse,json,struct,hashlib,pathlib
import numpy as np
from scipy.spatial import cKDTree
ORDER=('vertices','normals','uv','uv2','color','indices','tangent')
DIMS={'vertices':3,'normals':3,'uv':2,'uv2':2,'color':4,'indices':1,'tangent':4}

def read(path):
 with path.open('rb') as f:
  n=struct.unpack('<I',f.read(4))[0];head=json.loads(f.read(n));out={}
  for k in ORDER:
   data=f.read(head[k]);assert len(data)==head[k];ar=np.frombuffer(data,dtype='<i4' if k=='indices' else '<f4');out[k]=ar.reshape(-1,DIMS[k])
  assert f.read()==b'';return out

def canonical(t):
 t=tuple(t);m=t.index(min(t));return t[m:]+t[:m]

def compare(a,b):
 x,y=a['vertices'].astype(float),b['vertices'].astype(float);tree=cKDTree(y);dist,idx=tree.query(x);rev=cKDTree(x).query(y)[0];res=dict(vertices_generated=len(x),vertices_imported=len(y),position_max=float(max(dist.max(),rev.max())),positions_exact=bool(max(dist.max(),rev.max())==0.));
 uniq,rep=np.unique(y,axis=0,return_inverse=True);rt=b['indices'].reshape(-1,3);gt=a['indices'].reshape(-1,3);res['triangles']=len(rt);rs=sorted(canonical(rep[t])for t in rt);gs=sorted(canonical(rep[idx[t]])for t in gt)
 res['oriented_triangles_exact']=rs==gs;res['tri_hash_ref']=hashlib.sha256(np.asarray(rs,dtype='<i4').tobytes()).hexdigest();res['tri_hash_gen']=hashlib.sha256(np.asarray(gs,dtype='<i4').tobytes()).hexdigest()
 for k in ('normals','uv','uv2','color','tangent'):
  v,w=a[k].astype(float),b[k].astype(float)
  if len(v)!=len(x) or len(w)!=len(y):res[k+'_max']=None;continue
  # Match all attributes at shared positions rather than selecting a random seam vertex.
  d=cKDTree(np.column_stack((y,w))).query(np.column_stack((x,v)))[0];dr=cKDTree(np.column_stack((x,v))).query(np.column_stack((y,w)))[0];res[k+'_max']=float(max(d.max(),dr.max()))
  res[k+'_gt_tol']=int((d>{'normals':1e-4,'uv':1e-5,'uv2':1e-6,'color':1/255+1e-6,'tangent':1e-3}[k]).sum())
 return res

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('generated',type=pathlib.Path);p.add_argument('imported',type=pathlib.Path);p.add_argument('report',type=pathlib.Path);a=p.parse_args();one={p.name for p in a.generated.glob('*.bin')};two={p.name for p in a.imported.glob('*.bin')};assert one==two and one
 per={n[:-4]:compare(read(a.generated/n),read(a.imported/n))for n in sorted(one)}
 tests={'position_max':1e-5,'normals_max':1e-4,'uv_max':1e-5,'uv2_max':1e-6,'color_max':1/255+1e-6,'tangent_max':1e-3}
 summary={'lots':len(per),'triangles':sum(v['triangles']for v in per.values()),'oriented_triangles_pass':sum(v['oriented_triangles_exact']for v in per.values()),'positions_bit_equal':sum(v['positions_exact']for v in per.values())}
 for key,tol in tests.items():
  maximum=max((v[key]or float('inf') if v[key] is None else v[key],k)for k,v in per.items());summary[key]=[maximum[0],maximum[1]];summary[key+'_pass']=sum(v[key] is not None and v[key]<=tol for v in per.values())
 summary['appuis']=per['Appuis_0'];report=dict(summary=summary,per_lot=per);a.report.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(summary,indent=2,sort_keys=True))
 bad=[(k,{n:v[n]for n,t in tests.items()if v[n] is None or v[n]>t},v['oriented_triangles_exact'])for k,v in per.items() if not v['oriented_triangles_exact'] or any(v[n] is None or v[n]>t for n,t in tests.items())];print('lots_non_parity',len(bad));print(*bad,sep='\n');return bool(bad)
if __name__=='__main__':raise SystemExit(main())
