"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01351'
SCENE='E01351'
ROW={'origin': 'E01351', 'entrance_id': '101351', 'model': 'Cite5', 'sx': '1.199999958', 'sy': '1.087880015', 'sz': '1.115517258', 'shell_width': '19.967999301', 'shell_depth': '11.422896719', 'ground_storey_height': '4.065407617', 'upper_storey_height': '3.383306848', 'storeys': '3', 'door_width': '2.711999905', 'door_height': '2.982967002', 'door_local_x': '0.000000000', 'threshold_x': '2873.616895447', 'threshold_z': '1616.034043579', 'outward_x': '-0.284182688', 'outward_z': '-0.958770150'}
PROFILE=['Bureau des pesées des filés de laine', 'Bureau des pesées des filés de laine', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_filés_de_laine', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:scale:loom']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
