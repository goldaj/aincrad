"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01494'
SCENE='E01494'
ROW={'origin': 'E01494', 'entrance_id': '101494', 'model': 'Cite3', 'sx': '0.717222202', 'sy': '1.053997159', 'sz': '0.871551730', 'shell_width': '11.934577439', 'shell_depth': '8.924689713', 'ground_storey_height': '3.784903798', 'upper_storey_height': '3.277931165', 'storeys': '3', 'door_width': '1.620922176', 'door_height': '2.890060210', 'door_local_x': '0.000000000', 'threshold_x': '3220.059934082', 'threshold_z': '1648.035940857', 'outward_x': '0.450410138', 'outward_z': '-0.892821767'}
PROFILE=['Cabinet des peignes de jardin en relief', 'Cabinet des peignes de jardin en relief', 'occupants partagent formes et herbier', 'cabinet_des_peignes_de_jardin_en_relief', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:comb:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
