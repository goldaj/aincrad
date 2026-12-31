"""Explicit hero V10 update; V9.1 strict route and fitted-bed checks retained."""
import architecture_logette_batch_v9 as V9
import architecture_logette_batch_v9_1 as R
from architecture_logette_assets_v10 import hero_v10

def construire(row,profile,index,narrow=False):
 old=V9.hero_v9;V9.hero_v9=hero_v10
 try:return R.construire(row,profile,index+30,narrow)
 finally:V9.hero_v9=old
lancer=V9.lancer
