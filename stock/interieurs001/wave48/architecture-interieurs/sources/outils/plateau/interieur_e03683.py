"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03683'
SCENE='E03683'
ROW={'origin': 'E03683', 'entrance_id': '103683', 'model': 'Cite11', 'sx': '0.708333345', 'sy': '0.983026922', 'sz': '0.835344855', 'shell_width': '11.786666854', 'shell_depth': '8.553931313', 'ground_storey_height': '3.530049676', 'upper_storey_height': '3.057213727', 'storeys': '3', 'door_width': '1.600833359', 'door_height': '2.695459819', 'door_local_x': '0.000000000', 'threshold_x': '3190.681483765', 'threshold_z': '2091.877094116', 'outward_x': '-0.343331857', 'outward_z': '0.939214159'}
PROFILE=['Atelier des navettes à couvercle', 'Atelier des navettes à couvercle', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_couvercle', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:shuttle:memorybox']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
