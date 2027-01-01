"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01808'
SCENE='E01808'
ROW={'origin': 'E01808', 'entrance_id': '101808', 'model': 'Cite1', 'sx': '1.172222258', 'sy': '1.007517219', 'sz': '0.982758597', 'shell_width': '19.505778367', 'shell_depth': '10.063448037', 'ground_storey_height': '3.765091846', 'upper_storey_height': '3.133378550', 'storeys': '3', 'door_width': '2.649222302', 'door_height': '2.762612213', 'door_local_x': '0.000000000', 'threshold_x': '2498.582311974', 'threshold_z': '1717.314271545', 'outward_x': '0.121696103', 'outward_z': '0.992567408'}
PROFILE=['Maison des lectures et boissons', 'Maison des lectures et boissons', 'occupants partagent tasses et volumes', 'maison_des_lectures_et_boissons', 'tasses', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bookrest:bottle']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
