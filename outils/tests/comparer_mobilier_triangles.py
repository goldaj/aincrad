"""Compare sculpture signatures across two native GLB sets. Translation,
uniform scale, 4 yaw orientations, and triangle/vertex ordering invariant.
This is a stringent triangulation identity test, not a visual plagiarism detector.
Only named furniture parts are selected; shared structural windows, stairs,
walls, ceiling, floor, and Appuis are deliberately outside comparison.
"""
import argparse,hashlib,json,math,struct,pathlib,re
FORMATS={5120:'b',5121:'B',5122:'h',5123:'H',5125:'I',5126:'f'}
COUNTS={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}

def glb(path):
 f=path.open('rb');magic,ver,size=struct.unpack('<4sII',f.read(12));assert magic==b'glTF' and ver==2 and size==path.stat().st_size
 n,k=struct.unpack('<I4s',f.read(8));assert k==b'JSON';g=json.loads(f.read(n));n,k=struct.unpack('<I4s',f.read(8));assert k==b'BIN\0';buf=f.read(n);f.close();return g,buf

def access(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];assert v['buffer']==0 and 'sparse' not in a;fmt='<'+COUNTS[a['type']]*FORMATS[a['componentType']];n=struct.calcsize(fmt);offset=v.get('byteOffset',0)+a.get('byteOffset',0);stride=v.get('byteStride',n)
 return [struct.unpack_from(fmt,b,offset+j*stride)for j in range(a['count'])]

def shape(g,b,mesh):
 triangles=[];verts=[]
 for p in mesh['primitives']:
  assert p.get('mode',4)==4
  points=access(g,b,p['attributes']['POSITION']);inds=access(g,b,p['indices']);verts+=points
  triangles.extend(tuple(points[inds[j+k][0]]for k in range(3))for j in range(0,len(inds),3))
 mn=[min(v[k]for v in verts)for k in range(3)];mx=[max(v[k]for v in verts)for k in range(3)];mid=[(a+c)/2 for a,c in zip(mn,mx)];scale=max(c-a for a,c in zip(mn,mx));assert scale>0
 sig=[]
 for ang in range(4):
  def quant(v):
   x,y,z=((a-c)/scale for a,c in zip(v,mid));u,w=[(x,z),(-z,x),(-x,-z),(z,-x)][ang];return(round(u*1e4),round(y*1e4),round(w*1e4))
  payload=sorted(tuple(sorted(quant(v) for v in tri))for tri in triangles);sig.append(hashlib.sha256(json.dumps(payload,separators=(',',':')).encode()).hexdigest())
 return min(sig),len(triangles)

def collect(paths,regex):
 out={}
 for path in paths:
  g,b=glb(path)
  for mesh in g['meshes']:
   name=mesh.get('name','')
   if re.search(regex,name,re.I):out[path.stem+'/'+name]=shape(g,b,mesh)
 return out

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--a',nargs='+',type=pathlib.Path,required=True);p.add_argument('--b',nargs='+',type=pathlib.Path,required=True);p.add_argument('--pattern-a',required=True);p.add_argument('--pattern-b',required=True);a=p.parse_args();one=collect(a.a,a.pattern_a);two=collect(a.b,a.pattern_b);assert one and two
 overlaps=[(k,l)for k,v in one.items()for l,w in two.items()if v[0]==w[0]]
 print(json.dumps(dict(a_count=len(one),b_count=len(two),a=one,b=two,identical_normalised_meshes=overlaps),ensure_ascii=False,sort_keys=True));return bool(overlaps)
if __name__=='__main__':raise SystemExit(main())
