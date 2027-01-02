"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02451'
SCENE='E02451'
ROW={'origin': 'E02451', 'entrance_id': '102451', 'model': 'Cite9', 'sx': '0.746111115', 'sy': '1.035605311', 'sz': '1.009482758', 'shell_width': '12.415288949', 'shell_depth': '10.337103440', 'ground_storey_height': '3.870057049', 'upper_storey_height': '3.220732518', 'storeys': '3', 'door_width': '1.686211119', 'door_height': '2.839629764', 'door_local_x': '0.000000000', 'threshold_x': '2881.105358505', 'threshold_z': '1842.057686157', 'outward_x': '0.064880644', 'outward_z': '0.997893031'}
PROFILE=['Cabinet des écritoires du petit atelier de jardin', 'Cabinet des écritoires du petit atelier de jardin', 'occupants partagent lettres et herbier', 'cabinet_des_écritoires_du_petit_atelier_de_jardin', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:rake']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
