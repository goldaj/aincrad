"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00213'
SCENE='E00213'
ROW={'origin': 'E00213', 'entrance_id': '100213', 'model': 'Cite0', 'sx': '0.912777783', 'sy': '1.023344040', 'sz': '1.125862073', 'shell_width': '15.188622308', 'shell_depth': '11.528827627', 'ground_storey_height': '3.918384329', 'upper_storey_height': '3.182599964', 'storeys': '2', 'door_width': '2.062877789', 'door_height': '2.806009357', 'door_local_x': '0.000000000', 'threshold_x': '2412.681584167', 'threshold_z': '1292.090053406', 'outward_x': '0.581413189', 'outward_z': '-0.813608446'}
PROFILE=['Atelier des faiseurs de bancs de lecture', 'Atelier des faiseurs de bancs de lecture', 'occupants partagent formes et lettres', 'atelier_des_faiseurs_de_bancs_de_lecture', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bookrest:modelarch']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
