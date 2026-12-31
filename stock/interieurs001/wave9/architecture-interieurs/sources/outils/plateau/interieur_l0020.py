"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0020'
SCENE='L0020'
ROW={'origin': 'L0020', 'entrance_id': '300020', 'model': 'Logette0', 'sx': '1.381514349', 'sy': '1.065600038', 'sz': '1.320017820', 'shell_width': '12.886765852', 'shell_depth': '8.321392335', 'ground_storey_height': '4.314614552', 'upper_storey_height': '3.528201724', 'storeys': '3', 'door_width': '2.550275489', 'door_height': '3.065731308', 'door_local_x': '0.000000000', 'threshold_x': '3511.354480236', 'threshold_z': '4177.051813863', 'outward_x': '0.923879569', 'outward_z': '-0.382683343'}
PROFILE=['Logette : Mesures de tissu', 'Mesures de tissu', 'artisan voisin spécialisé en mesures de tissu', 'measure', 'textile', 'réserve', 'cordes', '6f664a', 'ad9e6c', '53727e', 'e3dbb6', '6a5475', 'atelier']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
