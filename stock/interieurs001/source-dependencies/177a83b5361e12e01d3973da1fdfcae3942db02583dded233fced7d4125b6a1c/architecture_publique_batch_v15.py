"""Prospective Cite E/R V12 identity + V13 corrected props; sequential only."""
import architecture_publique_batch_v12 as V12
import architecture_logette_batch_v13 as V13

def construire(row,profile,index,narrow=False):
 previous=V12.Q;V12.Q=V13
 try:return V12.construire(row,profile,index,narrow)
 finally:V12.Q=previous
lancer=V12.lancer
