"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00668'
SCENE='E00668'
ROW={'origin': 'E00668', 'entrance_id': '100668', 'model': 'Cite5', 'sx': '0.833333340', 'sy': '1.047102690', 'sz': '0.941379309', 'shell_width': '13.866666770', 'shell_depth': '9.639724120', 'ground_storey_height': '3.913022752', 'upper_storey_height': '3.256489365', 'storeys': '3', 'door_width': '1.883333347', 'door_height': '2.871155575', 'door_local_x': '0.000000000', 'threshold_x': '2242.622791595', 'threshold_z': '1440.265393982', 'outward_x': '0.527548989', 'outward_z': '-0.849524611'}
PROFILE=['Foyer des fabricants de housses de plateau', 'Foyer des fabricants de housses de plateau', 'occupants partagent formes et jetons', 'foyer_des_fabricants_de_housses_de_plateau', 'formes', 'effets', 'jetons', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:sewingbox:gameboard']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
