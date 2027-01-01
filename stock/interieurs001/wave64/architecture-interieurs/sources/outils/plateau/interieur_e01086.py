"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01086'
SCENE='E01086'
ROW={'origin': 'E01086', 'entrance_id': '101086', 'model': 'Cite8', 'sx': '1.012777771', 'sy': '1.088124633', 'sz': '1.054310364', 'shell_width': '16.852622109', 'shell_depth': '10.796138128', 'ground_storey_height': '4.166429219', 'upper_storey_height': '3.384067608', 'storeys': '2', 'door_width': '2.288877762', 'door_height': '2.983637743', 'door_local_x': '0.000000000', 'threshold_x': '2296.699189186', 'threshold_z': '1559.603016968', 'outward_x': '0.096193204', 'outward_z': '0.995362681'}
PROFILE=['Foyer des fabricants de housses de chandelier', 'Foyer des fabricants de housses de chandelier', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_chandelier', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:sewingbox:measure']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
