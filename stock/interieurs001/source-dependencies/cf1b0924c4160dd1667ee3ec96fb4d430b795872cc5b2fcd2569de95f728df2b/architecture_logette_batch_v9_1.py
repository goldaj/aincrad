"""Deterministic alternate furniture layout trials only; no tolerance, palette or role change.
Strictly same selected wide/narrow adapter per candidate, never fallback across adapters.
Prior V9 exports unaffected. Trial offset changes seed, furniture variation and orientation.
"""
import architecture_logette_batch_v9 as V9
RETRY_REASONS=('Pas de trajet','Station bloquée','Grille inaccessible','Unable to fit improved Logette','Narrow station blocked','Narrow path absent','Narrow path grid inaccessible','No accessible front pose')
OFFSETS=(0,1,7,13,19,25,31)

def construire(row,profile,index,narrow=False):
 errors=[]
 for offset in OFFSETS:
  try:
   p=V9.construire(row,profile,index+offset,narrow)
   print('V9.1 layout offset',offset,'narrow',narrow,'id',row['entrance_id'],flush=True)
   return p
  except ValueError as e:
   if not any(t in str(e)for t in RETRY_REASONS):raise
   errors.append((offset,str(e)));print('V9.1 layout refused',offset,str(e),flush=True)
 raise ValueError('All explicit furniture layout trials refused: '+str(errors))
lancer=V9.lancer
