"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01836'
SCENE='E01836'
ROW={'origin': 'E01836', 'entrance_id': '101836', 'model': 'Cite3', 'sx': '0.876111111', 'sy': '1.095385432', 'sz': '0.837931017', 'shell_width': '14.578488883', 'shell_depth': '8.580413615', 'ground_storey_height': '3.933529087', 'upper_storey_height': '3.406648694', 'storeys': '3', 'door_width': '1.980011110', 'door_height': '3.003546855', 'door_local_x': '0.000000000', 'threshold_x': '3768.015593262', 'threshold_z': '1721.779328918', 'outward_x': '-0.450877533', 'outward_z': '0.892585822'}
PROFILE=['Bureau des pesées des filés teints', 'Bureau des pesées des filés teints', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_filés_teints', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:scale:loom']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
