"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03502'
SCENE='E03502'
ROW={'origin': 'E03502', 'entrance_id': '103502', 'model': 'Cite9', 'sx': '0.749999993', 'sy': '1.107920766', 'sz': '0.968103480', 'shell_width': '12.479999876', 'shell_depth': '9.913379638', 'ground_storey_height': '4.140299902', 'upper_storey_height': '3.445633582', 'storeys': '3', 'door_width': '1.694999983', 'door_height': '3.037918740', 'door_local_x': '0.000000000', 'threshold_x': '2600.715395203', 'threshold_z': '2047.054273987', 'outward_x': '0.600280648', 'outward_z': '0.799789437'}
PROFILE=['Remise des époussettes pour maquettes de galeries', 'Remise des époussettes pour maquettes de galeries', 'occupants partagent effets et formes', 'remise_des_époussettes_pour_maquettes_de_galeries', 'effets', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:duster:bridge']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
