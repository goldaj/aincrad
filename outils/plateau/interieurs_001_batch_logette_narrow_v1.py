"""Experimental switchback Logette adapter, never selected implicitly.
Scope: Logette1 two storeys / Logette0 three, bounded broad-narrow dimensions.
Physical predecessor synthetic actual meshes passed positive-controlled native marcher.
Every actual address still requires dedicated floor, access, room and art QA.
"""
import math,heapq
from math import ceil,pi
from functools import lru_cache
import interieurs_001_batch_tronc as T
import interieurs_001_batch_logette_v1 as L
from interieurs_001_batch_logette_v1 import MaisonSpec,Interieur
from charpente_logis import mur,sol,poutres
from maillage import BOIS,GRÈS
STATE={}

def __getattr__(name):return getattr(T,name)

def qualify(s):
 if (s.model,s.count)not in (('Logette1',2),('Logette0',3)):raise ValueError('Narrow pilot only tested model pair')
 if not(9.50<=s.w<11.36 and 7.00<=s.d<=7.74 and .90<=s.sy<=1.02 and s.ground>=3.64 and s.upper>=2.98):raise ValueError('Narrow pilot dimensions outside conservative band')
 # Both half-volées: conservative actual tread/rise and 32-degree slope.
 run=max(3.2,ceil(max(s.ground,s.upper)/2/.195)*.258,max(s.ground,s.upper)/2/math.tan(math.radians(32.)))
 if run>3.70:raise ValueError('Narrow pilot run exceeds topology bound')
 return run

def configurer_coque(s,seed,colors,bois,layout='atelier'):
 run=qualify(s);cx=-s.door_x;X=s.w/2-.16;front=-.10;back=-s.d+.16;xl=cx-X+.091;xr=cx+X-.091;zl=back+.091;zr=front-.091;levels=[0,s.ground]+([s.ground+s.upper]if s.count==3 else[]);xa=cx-run/2;xb=cx+run/2;lane=1.24;zA=zl+.72;zB=zA+1.39;z0=zA-.67;z1=zB+.67;xbHole=xb+1.20;left=xa-.72;right=xb+.55;frontLane=(z1+zr)/2
 if not(xl+.40<left<xa-.55 and xbHole+.65<xr and right<xbHole-.30 and zr-z1>2.65):raise ValueError('Narrow corridor/landing reserve too small')
 state=dict(MODEL=s.model,CLE=s.origin.lower(),SCENE=s.origin.upper(),ID=s.id,VARIANTE=int(s.model[-1]),W=s.w,D=s.d,H=s.ground,U=s.upper,SX=s.sx,SY=s.sy,SZ=s.sz,DW=s.dw,DH=s.dh,CX=cx,X=X,FRONT=front,BACK=back,XL=xl,XR=xr,ZL=zl,ZR=zr,LEVELS=tuple(levels),BOIS_FENETRE=bois,LAYOUT=layout,VOLS=tuple((xa,xbHole,(z0+z1)/2,z1-z0)for _ in levels[:-1]));
 for k,v in state.items():setattr(T,k,v)
 STATE.clear();STATE.update(xa=xa,xb=xb,zA=zA,zB=zB,z0=z0,z1=z1,xbHole=xbHole,left=left,right=right,lane=lane,frontLane=frontLane,levels=levels)
 return {'level_y':levels,'vols':T.VOLS,'interior':(xl,xr,zl,zr),'layout':layout}

def coque_batch(d,colors,bois,floor,upper,*,lambris=.82,mat=GRÈS):
 q=STATE;xa,xb,zA,zB,z0,z1,xbHole,left,right,lane,frontLane,levels=[q[k]for k in ('xa','xb','zA','zB','z0','z1','xbHole','left','right','lane','frontLane','levels')];n=bois;mid=floor[0]
 for lev,y in enumerate(levels):
  hh=(levels[lev+1]-y if lev+1<len(levels) else T.U)-(.17 if lev+1<len(levels) else .145)
  for side,sgn in ((0,0),(2,0),(1,1),(3,-1)):
   w=2*T.X if side%2==0 else T.FRONT-T.BACK;x=T.CX if not sgn else T.CX+sgn*T.X;z=T.FRONT if side==0 else T.BACK if side==2 else (T.FRONT+T.BACK)/2;a=pi if side==0 else 0 if side==2 else sgn*pi/2
   mur(d,x,z,w,hh,y=y,a=a,baies=L.fenetres_logette(lev,side),ton=colors[lev%len(colors)],ep=.20,bois=bois,lambris=lambris)
  if lev==0:sol(d,T.XL,T.XR,T.ZL,T.ZR,teintes=floor,mat=mat)
  else:
   sol(d,T.XL,xa,T.ZL,T.ZR,y=y,teintes=upper);sol(d,xa,T.XR,z1,T.ZR,y=y,teintes=upper);sol(d,xbHole,T.XR,T.ZL,z1,y=y,teintes=upper)
   # Guards on exposed front/right edges of hole; left ramp endpoints remain open.
   m=d.lot('Garde'+str(lev),'Charpente');seen_posts=set()
   for ax,az,bx,bz in ((xa,z1,xbHole,z1),(xbHole,z0,xbHole,z1)):
    m.poutre((ax,y+.98,az),(bx,y+.98,bz),.065,bois,BOIS);length=math.hypot(bx-ax,bz-az);nx=ceil(length/.6)
    for i in range(nx+1):
     t=i/nx;xx=ax+(bx-ax)*t;zz=az+(bz-az)*t;post=(round(xx,8),round(zz,8))
     if post not in seen_posts:m.poutre((xx,y,zz),(xx,y+.98,zz),.064,bois,BOIS);seen_posts.add(post)
    d.bloc(((ax+bx)/2,y+.52,(az+bz)/2),(max(.09,abs(bx-ax)),1.04,max(.09,abs(bz-az))),plan=True)
 def flight(p,q,z,bas,haut,idx):
  rise=haut-bas;steps=ceil(rise/.195);step=abs(q-p)/steps
  if step<.258 or rise/steps>.202:raise ValueError('Narrow tread bound')
  sgn=1 if q>p else -1;d.rampe((p,bas+.001,z),(q,haut+.001,z),lane);m=d.lot('Degres'+str(idx),'Charpente')
  for j in range(steps):
   xx=p+sgn*(j+.5)*step;yy=bas+(j+1)*rise/steps;m.taille_douce((xx,yy-.033,z),(step+.003,.066,lane-.016),mid,BOIS,coupe=.008)
  for side in (-1,1):
   zz=z+side*(lane/2-.047);m.poutre((p,bas-.11,zz),(q,haut-.11,zz),.11,n,BOIS);m.poutre((p,bas+.98,zz),(q,haut+.98,zz),.065,n,BOIS)
   for j in range(0,steps+1,3):
    xx=p+(q-p)*j/steps;yy=bas+rise*j/steps;m.poutre((xx,yy-.025,zz),(xx,yy+.98,zz),.066,n,BOIS)
   d.appuis.face([(p,bas,z+side*lane/2),(q,haut,z+side*lane/2),(q,haut+1.05,z+side*lane/2),(p,bas+1.05,z+side*lane/2)],'b19568')
 for i,(bas,haut)in enumerate(zip(levels,levels[1:])):
  midY=(bas+haut)*.5;flight(xa,xb,zA,bas,midY,2*i);flight(xb,xa,zB,midY,haut,2*i+1);m=d.lot('Paliers'+str(i),'Charpente');m.taille_douce(((xb+xbHole)/2,midY-.047,(zA+zB)/2),(xbHole-xb,.094,z1-z0),mid,BOIS,coupe=.010);d.bloc(((xb+xbHole)/2,midY-.055,(zA+zB)/2),(xbHole-xb,.11,z1-z0),plan=False)
  m.poutre((xbHole-.04,midY+.97,z0),(xbHole-.04,midY+.97,z1),.065,n,BOIS);d.bloc((xbHole-.04,midY+.52,(zA+zB)/2),(.08,1.04,z1-z0),plan=False)
 poutres(d,T.CX-T.X,T.CX+T.X,T.BACK,T.FRONT,levels[-1]+T.U-.152,ton=bois,aisseliers=False)

def emprise_libre(d,x,z,y,w,de,h,margin=.07,protected=()):
 p=list(protected);p.extend((STATE['left'],STATE[k],y)for k in ('zA','zB'))
 return T.emprise_libre(d,x,z,y,w,de,h,margin=margin,protected=p)

libre_station=T.libre_station

def chemin(d,entries,vols):
 radius=.395;step=.13
 @lru_cache(maxsize=120000)
 def libre(x,z,y):
  for px,py,pz,qx,qy,qz,w in d.plan['volees']:
   if abs(y-py)>.02 and abs(y-qy)>.02:continue
   if min(px,qx)-.53<x<max(px,qx)+.53 and min(pz,qz)-w/2-.53<z<max(pz,qz)+w/2+.53:return False
  if not any(abs(yy-y)<.02 and abs(x-cx)<=w/2+.001 and abs(z-cz)<=dep/2+.001 for cx,cz,w,dep,yy in d.plan['pieces']):return False
  for cx,cz,w,dep,lo,h in d.plan['murs']:
   if lo+h>=y+.025 and lo<y+1.79 and max(abs(x-cx)-w/2,0)**2+max(abs(z-cz)-dep/2,0)**2<radius**2:return False
  return True
 def segment(a,b,y):
  for px,py,pz,qx,qy,qz,w in d.plan['volees']:
   if abs(y-py)>.02 and abs(y-qy)>.02:continue
   if T.coupe_rectangle_ouvert(a,b,min(px,qx)-.53,max(px,qx)+.53,min(pz,qz)-w/2-.53,max(pz,qz)+w/2+.53):return False
  n=max(1,math.ceil(math.dist(a,b)/.08));return all(libre(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,y)for i in range(n+1))
 def chercher(a,b,y):
  if not libre(*a,y)or not libre(*b,y):raise ValueError(f'Narrow station blocked {a} -> {b} at {y}')
  if segment(a,b,y):return [b]
  def tokey(q):return tuple(round(v/step)for v in q)
  def xy(k):return (k[0]*step,k[1]*step)
  def near(q):
   ix,iz=tokey(q);ok=[(ix+i,iz+j)for i in range(-2,3)for j in range(-2,3)if segment(q,xy((ix+i,iz+j)),y)]
   if not ok:raise ValueError('Narrow path grid inaccessible '+str(q))
   return min(ok,key=lambda k:math.dist(q,xy(k)))
  start,goal=near(a),near(b);cost={start:0};prev={};queue=[(0,start)]
  while queue:
   _,k=heapq.heappop(queue)
   if k==goal:break
   for i,j in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)):
    q=k[0]+i,k[1]+j
    if not segment(xy(k),xy(q),y):continue
    g=cost[k]+math.hypot(i,j)
    if g<cost.get(q,math.inf):cost[q]=g;prev[q]=k;heapq.heappush(queue,(g+math.dist(q,goal),q))
  if goal not in cost:raise ValueError('Narrow path absent')
  pts=[xy(goal)];k=goal
  while k!=start:k=prev[k];pts.append(xy(k))
  pts=[a]+list(reversed(pts))+[b];out=[];curr=pts[0];i=1
  while i<len(pts):
   j=i
   while j+1<len(pts)and segment(curr,pts[j+1],y):j+=1
   out.append(pts[j]);curr=pts[j];i=j+1
  return out
 for title,key,x,z,y,target in entries:d.repere(title,x,z,y);d.vue(key,(x,y+1.67,z),target,65 if key!='entree'else 71,int(y>0))
 q=STATE;xa,xb,zA,zB,left,right,levels=[q[k]for k in ('xa','xb','zA','zB','left','right','levels')];route=[]
 for level,y in enumerate(levels):
  stations=[(x,z)for _,_,x,z,yy,_ in entries if abs(yy-y)<.01]
  if level:stations=[(left,zB)]+stations
  else:route.append([*stations[0],y])
  if level<len(levels)-1:stations.append((left,zA))
  for a,b in zip(stations,stations[1:]):route.extend([[x,z,y]for x,z in chercher(a,b,y)])
  if level<len(levels)-1:
   h=levels[level+1];mid=(y+h)/2;route.extend([[xa,zA,y],[xb,zA,mid],[right,zA,mid],[right,zB,mid],[xb,zB,mid],[xa,zB,h],[left,zB,h]])
 d.plan['parcours']=route+list(reversed(route[:-1]));print('Narrow explicit folded route',len(d.plan['parcours']),'points',flush=True)
