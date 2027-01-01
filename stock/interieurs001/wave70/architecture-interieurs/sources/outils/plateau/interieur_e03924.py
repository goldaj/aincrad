"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03924'
SCENE='E03924'
ROW={'origin': 'E03924', 'entrance_id': '103924', 'model': 'Cite11', 'sx': '1.347222244', 'sy': '0.928429067', 'sz': '1.042241355', 'shell_width': '22.417778148', 'shell_depth': '10.672551472', 'ground_storey_height': '3.333988780', 'upper_storey_height': '2.887414399', 'storeys': '3', 'door_width': '3.044722272', 'door_height': '2.545752502', 'door_local_x': '0.000000000', 'threshold_x': '4366.724815369', 'threshold_z': '2141.201676636', 'outward_x': '-0.338245222', 'outward_z': '0.941058006'}
PROFILE=['Remise des époussettes de cloches de service', 'Remise des époussettes de cloches de service', 'occupants partagent effets et formes', 'remise_des_époussettes_de_cloches_de_service', 'effets', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:duster:bell']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
