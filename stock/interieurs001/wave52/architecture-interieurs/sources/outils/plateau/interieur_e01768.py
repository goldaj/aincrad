"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01768'
SCENE='E01768'
ROW={'origin': 'E01768', 'entrance_id': '101768', 'model': 'Cite4', 'sx': '0.746111117', 'sy': '0.946508050', 'sz': '1.109482755', 'shell_width': '12.415288986', 'shell_depth': '11.361103414', 'ground_storey_height': '3.624179323', 'upper_storey_height': '2.943640035', 'storeys': '2', 'door_width': '1.686211124', 'door_height': '2.595325073', 'door_local_x': '0.000000000', 'threshold_x': '2126.612042847', 'threshold_z': '1699.672714539', 'outward_x': '0.512642397', 'outward_z': '-0.858602221'}
PROFILE=['Bureau des pesées des potiers', 'Bureau des pesées des potiers', 'occupants partagent formes et lettres', 'bureau_des_pesées_des_potiers', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:scale:bottle']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
