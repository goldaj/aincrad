"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03557'
SCENE='E03557'
ROW={'origin': 'E03557', 'entrance_id': '103557', 'model': 'Cite4', 'sx': '1.375555568', 'sy': '1.041743875', 'sz': '1.139655178', 'shell_width': '22.889244654', 'shell_depth': '11.670069027', 'ground_storey_height': '3.988837296', 'upper_storey_height': '3.239823450', 'storeys': '2', 'door_width': '3.108755584', 'door_height': '2.856461704', 'door_local_x': '0.000000000', 'threshold_x': '2002.488155212', 'threshold_z': '2061.214627991', 'outward_x': '0.530954969', 'outward_z': '0.847400036'}
PROFILE=['Salle des modèles de couloirs', 'Salle des modèles de couloirs', 'occupants partagent formes et carte', 'salle_des_modèles_de_couloirs', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:modelarch:routeboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
