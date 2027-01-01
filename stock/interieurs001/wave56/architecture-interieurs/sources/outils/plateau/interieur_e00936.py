"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00936'
SCENE='E00936'
ROW={'origin': 'E00936', 'entrance_id': '100936', 'model': 'Cite10', 'sx': '1.357777755', 'sy': '1.005383849', 'sz': '1.029310322', 'shell_width': '22.593421836', 'shell_depth': '10.540137700', 'ground_storey_height': '4.052702296', 'upper_storey_height': '3.126743771', 'storeys': '2', 'door_width': '3.068577725', 'door_height': '2.756762514', 'door_local_x': '0.000000000', 'threshold_x': '2176.044527416', 'threshold_z': '1511.972213745', 'outward_x': '-0.029491789', 'outward_z': '-0.999565023'}
PROFILE=['Foyer des fabricants de housses de sièges', 'Foyer des fabricants de housses de sièges', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_sièges', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:sewingbox:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
