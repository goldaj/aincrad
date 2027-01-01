"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03621'
SCENE='E03621'
ROW={'origin': 'E03621', 'entrance_id': '103621', 'model': 'Cite0', 'sx': '0.739444436', 'sy': '0.966731191', 'sz': '1.054310350', 'shell_width': '12.304355414', 'shell_depth': '10.796137982', 'ground_storey_height': '3.701613729', 'upper_storey_height': '3.006534003', 'storeys': '2', 'door_width': '1.671144425', 'door_height': '2.650776925', 'door_local_x': '0.000000000', 'threshold_x': '4519.197557678', 'threshold_z': '2068.374002991', 'outward_x': '0.355270135', 'outward_z': '-0.934763677'}
PROFILE=['Maison des cloches de jeux de table', 'Maison des cloches de jeux de table', 'occupants partagent jetons et effets', 'maison_des_cloches_de_jeux_de_table', 'jetons', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:bell:gameboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
