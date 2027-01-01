"""Sequential authoring wrapper, corrected hero and role prop support. V9–V12 immutable."""
import architecture_logette_batch_v9 as V9
import architecture_logette_assets_v9 as Assets
import architecture_logette_batch_v9_1 as R
import architecture_logette_batch_v9_2 as Location
from architecture_logette_assets_v13 import hero_v13,object_role_v13

def construire(row,profile,index,narrow=False):
 oldhero,oldobject,oldasset=V9.hero_v9,V9.object_role,Assets.object_role;V9.hero_v9=hero_v13;V9.object_role=object_role_v13;Assets.object_role=object_role_v13
 try:
  try:return R.construire(row,profile,index+60,narrow)
  except ValueError as e:
   if not any(t in str(e)for t in R.RETRY_REASONS):raise
   return Location.construire(row,profile,index+60,narrow)
 finally:V9.hero_v9=oldhero;V9.object_role=oldobject;Assets.object_role=oldasset
lancer=V9.lancer
