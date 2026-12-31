"""Authoring-only shading residuals. Native and generated oriented triangles
must be the same. Map each shared face-corner by its oriented triangle, not a
nearest random seam vertex. Store ONLY attribute vectors where direct replay
misses declared tolerance; never store vertices or indices of geometry.
"""
import argparse,pathlib,json,sys,collections,gzip,struct
import numpy as np
from scipy.spatial import cKDTree
from comparer_banques_cpu import read,canonical

def load_glb(path):
 with path.open('rb') as f:
  magic,ver,size=struct.unpack('<4sII',f.read(12));assert magic==b'glTF' and ver==2
  n,k=struct.unpack('<I4s',f.read(8));assert k==b'JSON';g=json.loads(f.read(n));n,k=struct.unpack('<I4s',f.read(8));assert k==b'BIN\0';return g,f.read(n)

def glb_array(g,buf,i):
 a=g['accessors'][i];view=g['bufferViews'][a['bufferView']];ct={5121:'<u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']];dim={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
 dtype=np.dtype(ct);step=view.get('byteStride',dim*dtype.itemsize);start=view.get('byteOffset',0)+a.get('byteOffset',0);data=np.ndarray((a['count'],dim),dtype=dtype,buffer=buf,offset=start,strides=(step,dtype.itemsize)).copy()
 if a.get('normalized'):data=data.astype(np.float32)/np.iinfo(dtype).max
 return data

def mesh_raw(g,buf,name):
 m=next(x for x in g['meshes'] if x['name']==name);assert len(m['primitives'])==1;p=m['primitives'][0];a=p['attributes'];raw={k:glb_array(g,buf,a[v]) for k,v in {'vertices':'POSITION','uv':'TEXCOORD_0','uv2':'TEXCOORD_1','color':'COLOR_0','normals':'NORMAL'}.items()}
 raw['indices']=glb_array(g,buf,p['indices']).reshape(-1,3)[:,[0,2,1]].reshape(-1,1);raw['tangent']=np.zeros((len(raw['vertices']),4),dtype=np.float32)
 return raw

def mapping(a,b):
 x,y=a['vertices'].astype(float),b['vertices'].astype(float);dist,idx=cKDTree(y).query(x);assert dist.max()<1e-5
 _,rep=np.unique(y,axis=0,return_inverse=True);rt=b['indices'].reshape(-1,3);gt=a['indices'].reshape(-1,3)
 keys=collections.defaultdict(list)
 def ct(arr,r):
  g=list(r[arr]);m=g.index(min(g));return tuple(g[m:]+g[:m]),np.roll(arr,-m)
 for tri in rt:
  key,rot=ct(tri,rep);keys[key].append(rot)
 result=np.full(len(x),-1,dtype=np.int32);ambig=0;conflict=0
 for tri in gt:
  key,rot=ct(tri,rep[idx]);cands=keys[key];assert cands
  if len(cands)>1:
   ambig+=1
   def cost(c):return sum(float(np.linalg.norm(a[k][rot]-b[k][c]))for k in ('uv','uv2','color','normals'))
   j=min(range(len(cands)),key=lambda i:cost(cands[i]))
  else:j=0
  ref=cands.pop(j)
  for i,t in zip(rot,ref):
   if result[i]!=-1 and result[i]!=t:
    conflict+=1
    assert all(np.linalg.norm(b[k][result[i]]-b[k][t])<1e-6 for k in ('vertices','uv','uv2','color','normals','tangent'))
   result[i]=t
 assert all(not q for q in keys.values()) and (result>=0).all()
 return result,ambig,conflict

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('recipe',type=pathlib.Path);p.add_argument('generated',type=pathlib.Path);p.add_argument('imported',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);p.add_argument('--raw-glb',type=pathlib.Path,required=True);a=p.parse_args();g,buf=load_glb(a.raw_glb);recipe=json.loads(a.recipe.read_text());total_n=total_t=ambig=conflict=0
 for name,s in recipe['shape'].items():
  one=read(a.generated/(name+'.bin'));two=read(a.imported/(name+'.bin'));mp,am,co=mapping(one,two);ambig+=am;conflict+=co;raw=mesh_raw(g,buf,name);mpraw,_,_=mapping(one,raw)
  # Correction only where corresponding face corner exceeds tolerance. Keep
  # original generated tangent/normal on all other vertices and keep exact geometry.
  n=np.linalg.norm(one['normals']-two['normals'][mp],axis=1);t=np.linalg.norm(one['tangent']-two['tangent'][mp],axis=1)
  # Normalize residual threshold safety buffer to allow one packing ulp.
  nidx=np.where(n>0.000075)[0];tidx=np.where(t>0.00075)[0];total_n+=len(nidx);total_t+=len(tidx)
  # Packed values are original native Godot import basis decoded to float32.
  # 6 decimal precision is adequate for subsequent engine quantization.
  if len(nidx):s['normal_residuals']=[[int(i),*[round(float(x),9)for x in raw['normals'][mpraw[i]]]]for i in nidx]
  if len(tidx):s['tangent_residuals']=[[int(i),*[round(float(x),7)for x in two['tangent'][mp[i]]]]for i in tidx]
 print('vertex-mapping ambiguous',ambig,'equivalent duplicate references',conflict,'normal residuals',total_n,'tangent residuals',total_t)
 data=json.dumps(recipe,ensure_ascii=False,allow_nan=False,separators=(',',':'),sort_keys=True).encode();a.output.write_bytes(data);a.output.with_suffix('.json.gz').write_bytes(gzip.compress(data,compresslevel=9,mtime=0));print('raw',len(data),'compressed',a.output.with_suffix('.json.gz').stat().st_size)
if __name__=='__main__':main()
