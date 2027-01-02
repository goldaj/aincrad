"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00277'
SCENE='E00277'
ROW={'origin': 'E00277', 'entrance_id': '100277', 'model': 'Cite5', 'sx': '1.302222222', 'sy': '1.069522858', 'sz': '1.005172414', 'shell_width': '21.668977772', 'shell_depth': '10.292965517', 'ground_storey_height': '3.996806919', 'upper_storey_height': '3.326216087', 'storeys': '3', 'door_width': '2.943022221', 'door_height': '2.932631676', 'door_local_x': '0.000000000', 'threshold_x': '3008.379198914', 'threshold_z': '1316.334065857', 'outward_x': '-0.532580887', 'outward_z': '-0.846379111'}
PROFILE=['Bureau des mesures de sonnettes de service', 'Bureau des mesures de sonnettes de service', 'occupants partagent lettres et formes', 'bureau_des_mesures_de_sonnettes_de_service', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:bell:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
