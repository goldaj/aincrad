"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00824'
SCENE='E00824'
ROW={'origin': 'E00824', 'entrance_id': '100824', 'model': 'Cite0', 'sx': '0.810555576', 'sy': '1.020352483', 'sz': '1.073275814', 'shell_width': '13.487644784', 'shell_depth': '10.990344331', 'ground_storey_height': '3.906929657', 'upper_storey_height': '3.173296221', 'storeys': '2', 'door_width': '1.831855602', 'door_height': '2.797806508', 'door_local_x': '0.000000000', 'threshold_x': '2101.426531506', 'threshold_z': '1482.947510986', 'outward_x': '-0.031585205', 'outward_z': '-0.999501063'}
PROFILE=['Foyer des fabricants de housses de bougies', 'Foyer des fabricants de housses de bougies', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_bougies', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:sewingbox:measure']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
