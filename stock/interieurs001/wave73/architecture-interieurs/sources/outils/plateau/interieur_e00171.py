"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00171'
SCENE='E00171'
ROW={'origin': 'E00171', 'entrance_id': '100171', 'model': 'Cite1', 'sx': '1.142222240', 'sy': '1.066749096', 'sz': '0.886206904', 'shell_width': '19.006578077', 'shell_depth': '9.074758700', 'ground_storey_height': '3.986441371', 'upper_storey_height': '3.317589688', 'storeys': '3', 'door_width': '2.581422263', 'door_height': '2.925026021', 'door_local_x': '0.000000000', 'threshold_x': '2649.129105835', 'threshold_z': '1284.439150085', 'outward_x': '-0.313163813', 'outward_z': '0.949699124'}
PROFILE=['Bureau des inventaires de profils de charpentes', 'Bureau des inventaires de profils de charpentes', 'occupants partagent lettres et formes', 'bureau_des_inventaires_de_profils_de_charpentes', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:modelarch:shuttle']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
