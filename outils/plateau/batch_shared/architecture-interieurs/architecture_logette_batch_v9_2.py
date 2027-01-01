"""Explicit alternative desired furnishing locations, same geometry/margins/QA.
V9.1 seed variation was insufficient on one wide target. Preserve all furniture:
try mirrored seating location, then upper-level inventory/seat arrangement, with exact A* gating.
"""
import architecture_logette_batch_v9 as V9
import architecture_logette_batch_v9_1 as R
import architecture_logette_batch_v1 as B
RULES=(('seat',False,True),('seat',True,False),('seat',True,True),('upper',False,True),('upper',True,False),('upper',True,True),('storage_seat',False,True),('storage_seat',True,False))

def construire(row,profile,index,narrow=False):
 base=V9.pose_front;errors=[]
 for scope,fx,fz in RULES:
  def place(d,name,fn,desired,y,angle,entries,layout,required=True):
   L=B.L;changed=y>.02 and (name.startswith('Assise') if scope=='seat'else (name.startswith(('Assise','Coffre'))if scope=='storage_seat'else not name.startswith('Hero')))
   if changed:
    x,z=desired;desired=(2*L.CX-x if fx else x,-L.D-z if fz else z)
   return base(d,name,fn,desired,y,angle,entries,layout,required)
  V9.pose_front=place
  try:
   p=V9.construire(row,profile,index,narrow);print('V9.2 geometry variant',scope,fx,fz,'narrow',narrow,flush=True);return p
  except ValueError as e:
   if not any(t in str(e)for t in R.RETRY_REASONS):raise
   errors.append((scope,fx,fz,str(e)));print('V9.2 refused',scope,fx,fz,str(e),flush=True)
  finally:V9.pose_front=base
 raise ValueError('All explicit location rules refused: '+str(errors))
lancer=V9.lancer
