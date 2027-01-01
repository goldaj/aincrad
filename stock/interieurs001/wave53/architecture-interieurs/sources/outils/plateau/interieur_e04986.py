"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04986'
SCENE='E04986'
ROW={'origin': 'E04986', 'entrance_id': '104986', 'model': 'Cite5', 'sx': '0.855000002', 'sy': '0.972705960', 'sz': '0.826724143', 'shell_width': '14.227200033', 'shell_depth': '8.465655228', 'ground_storey_height': '3.635002174', 'upper_storey_height': '3.025115536', 'storeys': '3', 'door_width': '1.932300004', 'door_height': '2.667159743', 'door_local_x': '0.000000000', 'threshold_x': '1683.032750549', 'threshold_z': '2311.246336365', 'outward_x': '-0.677389707', 'outward_z': '-0.735624351'}
PROFILE=['Foyer des jardiniers de réserves communes', 'Foyer des jardiniers de réserves communes', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_réserves_communes', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:rake:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
