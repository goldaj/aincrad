"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03735'
SCENE='E03735'
ROW={'origin': 'E03735', 'entrance_id': '103735', 'model': 'Cite7', 'sx': '0.991666653', 'sy': '1.060433269', 'sz': '1.262068970', 'shell_width': '16.501333114', 'shell_depth': '12.923586251', 'ground_storey_height': '3.808015867', 'upper_storey_height': '3.297947465', 'storeys': '3', 'door_width': '2.241166637', 'door_height': '2.907708022', 'door_local_x': '0.000000000', 'threshold_x': '3415.282251129', 'threshold_z': '2092.938682251', 'outward_x': '0.342348147', 'outward_z': '-0.939573172'}
PROFILE=['Maison des souvenirs de foyer', 'Maison des souvenirs de foyer', 'occupants partagent souvenirs et formes', 'maison_des_souvenirs_de_foyer', 'souvenirs', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:memorybox:comb']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
