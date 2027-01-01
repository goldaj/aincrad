"""Prospective physically adjacent dining seats and inhabited shelving.
Only Cite E/R wide adapter. Explicit measurement and refusal if paired scene
cannot fit; no route, capsule or geometry tolerance relax. Sequential only.
"""
import architecture_logette_batch_v9 as V9
import architecture_logette_batch_v13 as V13
import architecture_publique_batch_v15 as V15
from architecture_role_assets_v17 import object_role_v17,hero_v17,dining_chairs
from math import pi

def construire(row,profile,index,narrow=False):
 if narrow:raise ValueError('Dining V17 pilot only straight-stair Cite')
 oldpose=V9.pose_front;oldhero=V13.hero_v13;oldobject=V13.object_role_v13;V13.hero_v13=hero_v17;V13.object_role_v13=object_role_v17;col=tuple(profile[7:12])
 def pose(d,name,fn,desired,y,angle,entries,layout,required=True):
  if name.startswith('Repas'):
   out=oldpose(d,name,fn,desired,y,angle,entries,layout,required)
   if out:d._dining_measure=(y,out[-1])
   return out
  if name.startswith('Assise') and y>0 and getattr(d,'_dining_measure',None) and abs(d._dining_measure[0]-y)<.02:
   tx,tz,tw,td,_=d._dining_measure[1];along_x=tw>=td;side=-1 if layout%2 else 1;seatd=.44;gap=.43
   desired=(tx,tz+side*(td/2+seatd/2+gap))if along_x else (tx+side*(tw/2+seatd/2+gap),tz);theta=(pi if side>0 else 0.) if along_x else (pi/2 if side>0 else -pi/2)
   out=oldpose(d,name,lambda m:dining_chairs(m,layout,col),desired,y,theta,entries,layout,required)
   if not out:return None
   x,z,w,de,_=out[-1];delta=abs(z-tz)-(td+de)/2 if along_x else abs(x-tx)-(tw+w)/2;overlap=min(tx+tw/2,x+w/2)-max(tx-tw/2,x-w/2)if along_x else min(tz+td/2,z+de/2)-max(tz-td/2,z-de/2)
   if not (.18<=delta<=.62 and overlap>=.55*min(tw,w)if along_x else .18<=delta<=.62 and overlap>=.55*min(td,de)):
    raise ValueError('Unable to fit improved Logette adjacent dining seats')
   print('V17 dining adjacency',round(delta,5),round(overlap,5),flush=True);return out
  return oldpose(d,name,fn,desired,y,angle,entries,layout,required)
 V9.pose_front=pose
 try:return V15.construire(row,profile,index,narrow)
 finally:V9.pose_front=oldpose;V13.hero_v13=oldhero;V13.object_role_v13=oldobject
lancer=V13.lancer
