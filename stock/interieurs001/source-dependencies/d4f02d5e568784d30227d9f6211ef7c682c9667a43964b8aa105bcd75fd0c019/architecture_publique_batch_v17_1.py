"""Explicit alternative dining table placements after V17 pair refusal.
Same V17 art, seat group, measured adjacency, capsule and route margins.
Never fall back to detached dining seats or another role.
"""
import architecture_publique_batch_v17 as V17
import architecture_logette_batch_v9 as V9
import architecture_logette_batch_v1 as B
from math import pi
RULES=((None,pi/2,False),((.19,.25),pi/2,False),((-.19,.25),pi/2,False),((.18,.18),0.,True),((-.18,.18),0.,True),((.14,.44),pi/2,True),((-.14,.44),pi/2,True))

def construire(row,profile,index,narrow=False):
 orig=V9.pose_front;errors=[]
 for xy,theta,move_chest in RULES:
  def redirect(d,name,fn,desired,y,angle,entries,layout,required=True):
   L=B.L
   if name.startswith('Repas'):
    if xy is not None:desired=(L.CX+L.W*xy[0],-L.D*xy[1])
    angle=theta
   elif move_chest and name.startswith('Coffre') and y>0 and getattr(d,'_dining_measure',None) and abs(d._dining_measure[0]-y)<.02:
    tx,tz,*_=d._dining_measure[1];desired=(L.CX+(-1 if tx>L.CX else 1)*L.W*.28,-L.D*.60)
   return orig(d,name,fn,desired,y,angle,entries,layout,required)
  V9.pose_front=redirect
  try:
   p=V17.construire(row,profile,index,narrow);print('V17.1 dining arrangement',xy,theta,move_chest,flush=True);return p
  except ValueError as e:
   if 'Unable to fit improved Logette adjacent dining seats'not in str(e) and 'Pas de trajet'not in str(e) and 'Station bloquée'not in str(e):raise
   errors.append((xy,theta,move_chest,str(e)));print('V17.1 refused explicit arrangement',xy,theta,move_chest,flush=True)
  finally:V9.pose_front=orig
 raise ValueError('All explicit V17.1 dining arrangements refused: '+str(errors))
lancer=V17.lancer
