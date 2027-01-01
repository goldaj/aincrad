"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00616'
SCENE='E00616'
ROW={'origin': 'E00616', 'entrance_id': '100616', 'model': 'Cite3', 'sx': '1.022777734', 'sy': '1.067581058', 'sz': '0.943965503', 'shell_width': '17.019021487', 'shell_depth': '9.666206751', 'ground_storey_height': '3.833683578', 'upper_storey_height': '3.320177089', 'storeys': '3', 'door_width': '2.311477678', 'door_height': '2.927307260', 'door_local_x': '0.000000000', 'threshold_x': '2032.254659729', 'threshold_z': '1432.571506042', 'outward_x': '0.069234141', 'outward_z': '0.997600438'}
PROFILE=['Salle des peignes de toilette', 'Salle des peignes de toilette', 'occupants partagent formes et souvenirs', 'salle_des_peignes_de_toilette', 'formes', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:comb:bottle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
