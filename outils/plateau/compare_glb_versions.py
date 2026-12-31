"""Compare concrete GLB accessor arrays, without assuming export byte identity."""
import argparse,hashlib,json,math,struct,pathlib,numpy as np
P=pathlib.Path

def parse(p):
 b=p.read_bytes();assert b[:4]==b'glTF' and struct.unpack_from('<II',b,4)==(2,len(b));n,typ=struct.unpack_from('<II',b,12);assert typ==0x4e4f534a;d=json.loads(b[20:20+n]);size,typ=struct.unpack_from('<II',b,20+n);assert typ==0x004e4942 and 28+n+size==len(b);return d,b[28+n:]
def acc(d,b,i):
 a=d['accessors'][i];assert 'sparse' not in a;v=d['bufferViews'][a['bufferView']];ct={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1',5122:'<i2',5120:'i1'}[a['componentType']];dim={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];dt=np.dtype(ct);return np.ndarray((a['count'],dim),dtype=dt,buffer=b,offset=v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',dt.itemsize*dim),dt.itemsize))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def compare(a,b):
 A,X=parse(a);B,Y=parse(b);dif=[];stats={};tri=app=0
 assert {k:v for k,v in A.items() if k!='asset'}=={k:v for k,v in B.items() if k!='asset'},'metadata not exact'
 for m,n in zip(A['meshes'],B['meshes']):
  assert m==n
  for p in m['primitives']:
   idx=acc(A,X,p['indices']);tri+=len(idx)//3
   if m['name'].startswith('Appuis'):app+=len(idx)//3
   for key,i in {**p['attributes'],'indices':p['indices']}.items():
    x,y=acc(A,X,i),acc(B,Y,i);assert x.shape==y.shape;z=stats.setdefault(key,{'arrays':0,'exact_arrays':0,'components':0,'different_components':0,'max_abs':0.});z['arrays']+=1;z['components']+=x.size
    if np.array_equal(x,y):z['exact_arrays']+=1;continue
    delta=np.abs(x.astype('float64')-y.astype('float64'));z['different_components']+=int(np.count_nonzero(delta));z['max_abs']=max(z['max_abs'],float(delta.max()));r={'mesh':m['name'],'attribute':key,'count':int(np.count_nonzero(delta)),'max_abs':float(delta.max())}
    if key=='NORMAL':
     indexes=np.where(np.any(delta!=0,axis=1))[0];angles=np.degrees(np.arccos(np.clip(np.sum(x[indexes].astype('float64')*y[indexes].astype('float64'),axis=1)/(np.linalg.norm(x[indexes].astype('float64'),axis=1)*np.linalg.norm(y[indexes].astype('float64'),axis=1)),-1,1)));r['max_angle_deg']=float(angles.max());r['sample_index']=int(indexes[0]);r['sample_original']=x[indexes[0]].tolist();r['sample_other']=y[indexes[0]].tolist()
    dif.append(r)
 return {'original_sha256':sha(a),'other_sha256':sha(b),'bytes':[a.stat().st_size,b.stat().st_size],'generator':[A['asset']['generator'],B['asset']['generator']],'metadata_exact_except_asset':True,'meshes':len(A['meshes']),'triangles':tri,'appuis_triangles':app,'attributes':stats,'differences':dif}
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('original',type=P);p.add_argument('other',type=P);a=p.parse_args();print(json.dumps(compare(a.original,a.other),indent=2))
