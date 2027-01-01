"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03029'
SCENE='E03029'
ROW={'origin': 'E03029', 'entrance_id': '103029', 'model': 'Cite0', 'sx': '0.880000026', 'sy': '1.002687931', 'sz': '0.910344846', 'shell_width': '14.643200435', 'shell_depth': '9.321931228', 'ground_storey_height': '3.839292088', 'upper_storey_height': '3.118359466', 'storeys': '2', 'door_width': '1.988800059', 'door_height': '2.749370307', 'door_local_x': '0.000000000', 'threshold_x': '3847.712229767', 'threshold_z': '1949.924805908', 'outward_x': '-0.287026158', 'outward_z': '0.957922744'}
PROFILE=['Atelier des peignes de voyage', 'Atelier des peignes de voyage', 'occupants partagent formes et souvenirs', 'atelier_des_peignes_de_voyage', 'formes', 'effets', 'souvenirs', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:comb:memorybox']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
