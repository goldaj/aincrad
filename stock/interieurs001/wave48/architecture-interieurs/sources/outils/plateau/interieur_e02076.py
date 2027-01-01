"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02076'
SCENE='E02076'
ROW={'origin': 'E02076', 'entrance_id': '102076', 'model': 'Cite1', 'sx': '1.133333332', 'sy': '1.049791813', 'sz': '0.992241406', 'shell_width': '18.858666645', 'shell_depth': '10.160552000', 'ground_storey_height': '3.923072005', 'upper_storey_height': '3.264852538', 'storeys': '3', 'door_width': '2.561333330', 'door_height': '2.878529151', 'door_local_x': '0.000000000', 'threshold_x': '2987.401887207', 'threshold_z': '1764.551206970', 'outward_x': '-0.127583940', 'outward_z': '-0.991827777'}
PROFILE=['Atelier des flacons de lecture', 'Atelier des flacons de lecture', 'occupants partagent formes et lettres', 'atelier_des_flacons_de_lecture', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bottle:bookrest']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
