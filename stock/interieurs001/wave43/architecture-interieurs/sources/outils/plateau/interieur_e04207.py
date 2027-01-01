"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04207'
SCENE='E04207'
ROW={'origin': 'E04207', 'entrance_id': '104207', 'model': 'Cite2', 'sx': '1.147777772', 'sy': '1.012818217', 'sz': '0.826724149', 'shell_width': '19.099022131', 'shell_depth': '8.465655291', 'ground_storey_height': '4.082670234', 'upper_storey_height': '3.149864656', 'storeys': '2', 'door_width': '2.593977765', 'door_height': '2.777147552', 'door_local_x': '0.000000000', 'threshold_x': '2813.949302979', 'threshold_z': '2182.528963623', 'outward_x': '-0.640377847', 'outward_z': '-0.768060032'}
PROFILE=['Atelier des ardoises de mesures', 'Atelier des ardoises de mesures', 'occupants partagent graphique et lettres', 'atelier_des_ardoises_de_mesures', 'graphique', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:slate:measure']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
