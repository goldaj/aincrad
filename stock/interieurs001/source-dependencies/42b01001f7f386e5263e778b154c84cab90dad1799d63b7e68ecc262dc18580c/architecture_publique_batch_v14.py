"""Prospective Cite V11 room/station adapter with V13 corrected props/furniture.
Sequential authoring only. V11 and V13 sources are immutable; no shader changes.
"""
import architecture_publique_batch_v11 as V11
import architecture_logette_batch_v13 as V13

def construire(row,profile,index,narrow=False):
 previous=V11.Q;V11.Q=V13
 try:return V11.construire(row,profile,index,narrow)
 finally:V11.Q=previous
lancer=V11.lancer
