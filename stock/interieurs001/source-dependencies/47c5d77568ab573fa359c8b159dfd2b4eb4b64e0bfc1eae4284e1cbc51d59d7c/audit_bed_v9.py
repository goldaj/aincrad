"""Targeted actual GLB bed witness (not global physical/art certification).
Reads native mesh local positions, welds 1e-5, classifies explicit fitted V9 mattress and cloth components.
Samples central XZ region, separately checks actual top/underside and signed gap. No automatic repair.
"""
import argparse,pathlib,json,sys,hashlib,numpy as np
from surfaces import surfaces

def components(p,tri):
 _,idx=np.unique(np.rint(p/1e-5).astype(np.int64),axis=0,return_inverse=True);idx=idx.reshape(-1);roots=list(range(int(idx.max())+1))
 def root(x):
  while roots[x]!=x:roots[x]=roots[roots[x]];x=roots[x]
  return x
 for a,b,c in idx[tri]:
  aa=root(int(a));roots[root(int(b))]=aa;roots[root(int(c))]=aa
 d={}
 for i,t in enumerate(idx[tri]):d.setdefault(root(int(t[0])),[]).append(i)
 return [tri[np.array(v)]for v in d.values()]

def sample(t,q):
 a=t[:,0,:];b=t[:,1,:];c=t[:,2,:];u=(b-a)[:,[0,2]];v=(c-a)[:,[0,2]];w=q-a[:,[0,2]];den=u[:,0]*v[:,1]-u[:,1]*v[:,0];mask=np.abs(den)>1e-10;den=np.where(mask,den,1.);s=(w[:,0]*v[:,1]-w[:,1]*v[:,0])/den;z=(u[:,0]*w[:,1]-u[:,1]*w[:,0])/den;mask &= (s>=-1e-7)&(z>=-1e-7)&(s+z<=1+1e-7);return (a[:,1]+s*(b[:,1]-a[:,1])+z*(c[:,1]-a[:,1]))[mask]

def audit(pth):
 beds=[]
 for name,p,tri,mat in surfaces(pth,'SerieLit'):
  cc=components(p,tri);info=[]
  for i,t in enumerate(cc):
   q=p[t].reshape(-1,3);lo=q.min(0);hi=q.max(0);dims=hi-lo;info.append((i,t,lo,hi,dims))
  matt=[x for x in info if abs(x[2][1]-.496)<.003 and abs(x[3][1]-.645)<.003 and x[4][0]>.8 and x[4][2]>1.6]
  quilt=[x for x in info if len(x[1])>=2000 and x[4][0]>1.0 and x[4][2]>1.0 and x[3][1]>.65 and x[3][1]<.69]
  pillow=[x for x in info if abs(x[2][1]-.646)<.003 and abs(x[3][1]-.762)<.004 and .55<x[4][0]<.82 and .32<x[4][2]<.50]
  if len(matt)!=1 or len(quilt)!=1 or len(pillow)!=1:raise ValueError((name,'bed component classification',[(i,len(t),lo.tolist(),hi.tolist())for i,t,lo,hi,dims in info]))
  ma,qu,pi=matt[0],quilt[0],pillow[0];mt=p[ma[1]].astype(float);qt=p[qu[1]].astype(float);pt=p[pi[1]].astype(float)
  minx,maxx=ma[2][0]*.85,ma[3][0]*.85;zs=np.linspace(-.20,.80,21);gaps=[];thickness=[]
  for x in np.linspace(minx,maxx,21):
   for z in zs:
    q=np.array([x,z]);m=sample(mt,q);f=sample(qt,q)
    if len(m)==0 or len(f)<2:raise ValueError(('missing central support sample',name,x,z,len(m),len(f)))
    gaps.append(float(f.min()-m.max()));thickness.append(float(f.max()-f.min()))
  pgs=[]
  for x in np.linspace(pi[2][0]*.5,pi[3][0]*.5,9):
   for z in np.linspace(pi[2][2]+.08,pi[3][2]-.08,9):
    m=sample(mt,np.array([x,z]));f=sample(pt,np.array([x,z]))
    if len(m)==0 or len(f)==0:raise ValueError('missing pillow sample')
    pgs.append(float(f.min()-m.max()))
  cross=np.cross(qt[:,1]-qt[:,0],qt[:,2]-qt[:,0]);up=int(sum(cross[:,1]>1e-9));dn=int(sum(cross[:,1]<-1e-9));result={'mesh':name,'mattress_component':ma[0],'quilt_component':qu[0],'pillow_component':pi[0],'samples':len(gaps),'gap_mm':[min(gaps)*1000,max(gaps)*1000],'quilt_thickness_mm':[min(thickness)*1000,max(thickness)*1000],'upward_triangles':up,'downward_triangles':dn,'pillow_samples':len(pgs),'pillow_gap_mm':[min(pgs)*1000,max(pgs)*1000]};beds.append(result)
 if not beds:raise ValueError('no bed')
 return {'schema':'aincrad.targeted-fitted-bed-witness/1','asset_sha256':hashlib.sha256(pth.read_bytes()).hexdigest(),'scope':'central fabric underside vs mattress actual top, top-and-bottom separation, center pillow support; no outer drape/global crossing verdict','beds':beds}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('glb',type=pathlib.Path);a.add_argument('--out',required=True,type=pathlib.Path);a=a.parse_args();d=audit(a.glb);a.out.open('x').write(json.dumps(d,indent=2)+'\n');print(json.dumps(d))
