"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01388'
SCENE='E01388'
ROW={'origin': 'E01388', 'entrance_id': '101388', 'model': 'Cite9', 'sx': '0.987222199', 'sy': '1.087448716', 'sz': '1.075000021', 'shell_width': '16.427377396', 'shell_depth': '11.008000212', 'ground_storey_height': '4.063795852', 'upper_storey_height': '3.381965507', 'storeys': '3', 'door_width': '2.231122170', 'door_height': '2.981784380', 'door_local_x': '0.000000000', 'threshold_x': '1756.009065857', 'threshold_z': '1623.959364319', 'outward_x': '-0.472550780', 'outward_z': '-0.881303444'}
PROFILE=['Foyer des repas des fabricants de pinceaux', 'Foyer des repas des fabricants de pinceaux', 'occupants partagent effets et formes', 'foyer_des_repas_des_fabricants_de_pinceaux', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:breadboard:comb']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
