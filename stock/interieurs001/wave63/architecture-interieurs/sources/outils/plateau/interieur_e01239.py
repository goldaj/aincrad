"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01239'
SCENE='E01239'
ROW={'origin': 'E01239', 'entrance_id': '101239', 'model': 'Cite8', 'sx': '1.097222202', 'sy': '0.938125253', 'sz': '0.941379308', 'shell_width': '18.257777447', 'shell_depth': '9.639724114', 'ground_storey_height': '3.592081593', 'upper_storey_height': '2.917569536', 'storeys': '2', 'door_width': '2.479722177', 'door_height': '2.572339443', 'door_local_x': '0.000000000', 'threshold_x': '1475.031765442', 'threshold_z': '1598.218045654', 'outward_x': '-0.667702633', 'outward_z': '0.744428099'}
PROFILE=['Bureau des pesées des filés de soie', 'Bureau des pesées des filés de soie', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_filés_de_soie', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:scale:loom']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
