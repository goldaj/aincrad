"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03040'
SCENE='E03040'
ROW={'origin': 'E03040', 'entrance_id': '103040', 'model': 'Cite3', 'sx': '1.071666680', 'sy': '1.072550654', 'sz': '1.060344857', 'shell_width': '17.832533553', 'shell_depth': '10.857931337', 'ground_storey_height': '3.851529400', 'upper_storey_height': '3.335632535', 'storeys': '3', 'door_width': '2.421966696', 'door_height': '2.940933894', 'door_local_x': '0.000000000', 'threshold_x': '912.233509369', 'threshold_z': '1944.057948608', 'outward_x': '0.462986646', 'outward_z': '-0.886365255'}
PROFILE=["Maison des cultivateurs d'herbes", "Maison des cultivateurs d'herbes", 'occupants partagent herbier et formes', "maison_des_cultivateurs_d'herbes", 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:herbariumopen:rake']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
