"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01138'
SCENE='E01138'
ROW={'origin': 'E01138', 'entrance_id': '101138', 'model': 'Cite11', 'sx': '0.749999985', 'sy': '1.000489950', 'sz': '0.954310360', 'shell_width': '12.479999750', 'shell_depth': '9.772138089', 'ground_storey_height': '3.592759411', 'upper_storey_height': '3.111523745', 'storeys': '3', 'door_width': '1.694999966', 'door_height': '2.743343443', 'door_local_x': '0.000000000', 'threshold_x': '3849.258516541', 'threshold_z': '1564.617813110', 'outward_x': '0.570713571', 'outward_z': '-0.821149207'}
PROFILE=['Foyer des repas après tri des accessoires', 'Foyer des repas après tri des accessoires', 'occupants partagent effets et formes', 'foyer_des_repas_après_tri_des_accessoires', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:breadboard:comb']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
