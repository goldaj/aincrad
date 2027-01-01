"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03162'
SCENE='E03162'
ROW={'origin': 'E03162', 'entrance_id': '103162', 'model': 'Cite4', 'sx': '1.301666638', 'sy': '0.998913348', 'sz': '0.887068928', 'shell_width': '21.659732857', 'shell_depth': '9.083585827', 'ground_storey_height': '3.824839208', 'upper_storey_height': '3.106620511', 'storeys': '2', 'door_width': '2.941766602', 'door_height': '2.739020399', 'door_local_x': '0.000000000', 'threshold_x': '2679.467373352', 'threshold_z': '1971.255917664', 'outward_x': '-0.628098909', 'outward_z': '-0.778133511'}
PROFILE=['Maison des peseurs de draps', 'Maison des peseurs de draps', 'occupants partagent formes et lettres', 'maison_des_peseurs_de_draps', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:scale:loom']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
