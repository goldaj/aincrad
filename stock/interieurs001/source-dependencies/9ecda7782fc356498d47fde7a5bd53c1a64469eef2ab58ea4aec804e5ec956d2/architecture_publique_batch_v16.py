"""Prospective V16 props for Cite E/R V15, sequential authoring only."""
import architecture_logette_batch_v13 as V13
import architecture_publique_batch_v15 as V15
from architecture_role_assets_v16 import object_role_v16

def construire(row,profile,index,narrow=False):
 old=V13.object_role_v13;V13.object_role_v13=object_role_v16
 try:return V15.construire(row,profile,index,narrow)
 finally:V13.object_role_v13=old
lancer=V13.lancer
