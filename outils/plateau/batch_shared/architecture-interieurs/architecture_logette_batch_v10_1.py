"""V10 route refusal recovery: preserve hero, color, all furnishing and adapter.
Attempt exact V10 first, then explicit V9.2 alternate furniture initial locations.
No relaxed geometry/route thresholds and no cross-adapter fallback.
"""
import architecture_logette_batch_v10 as V10
import architecture_logette_batch_v9 as V9
import architecture_logette_batch_v9_1 as R
import architecture_logette_batch_v9_2 as Location
from architecture_logette_assets_v10 import hero_v10

def construire(row,profile,index,narrow=False):
 try:return V10.construire(row,profile,index,narrow)
 except ValueError as e:
  if not any(t in str(e)for t in R.RETRY_REASONS):raise
 old=V9.hero_v9;V9.hero_v9=hero_v10
 try:return Location.construire(row,profile,index+30,narrow)
 finally:V9.hero_v9=old
lancer=V10.lancer
