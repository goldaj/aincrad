"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00956'
SCENE='E00956'
ROW={'origin': 'E00956', 'entrance_id': '100956', 'model': 'Cite3', 'sx': '1.088333322', 'sy': '1.105450392', 'sz': '1.103448275', 'shell_width': '18.109866474', 'shell_depth': '11.299310336', 'ground_storey_height': '3.969672357', 'upper_storey_height': '3.437950718', 'storeys': '3', 'door_width': '2.459633307', 'door_height': '3.031144974', 'door_local_x': '0.000000000', 'threshold_x': '4167.334069214', 'threshold_z': '1518.199588318', 'outward_x': '0.494548798', 'outward_z': '-0.869149864'}
PROFILE=['Foyer des fabricants de coffrets de voyage', 'Foyer des fabricants de coffrets de voyage', 'occupants partagent formes et carte', 'foyer_des_fabricants_de_coffrets_de_voyage', 'formes', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:memorybox:bridge']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
