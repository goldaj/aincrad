"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01450'
SCENE='E01450'
ROW={'origin': 'E01450', 'entrance_id': '101450', 'model': 'Cite4', 'sx': '1.047222256', 'sy': '0.991000414', 'sz': '1.050862082', 'shell_width': '17.425778332', 'shell_depth': '10.760827718', 'ground_storey_height': '3.794540585', 'upper_storey_height': '3.082011287', 'storeys': '2', 'door_width': '2.366722297', 'door_height': '2.717323135', 'door_local_x': '0.000000000', 'threshold_x': '1484.636438599', 'threshold_z': '1647.008956909', 'outward_x': '-0.645590984', 'outward_z': '0.763683364'}
PROFILE=['Atelier des coffrets de consultation', 'Atelier des coffrets de consultation', 'occupants partagent formes et lettres', 'atelier_des_coffrets_de_consultation', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:memorybox:ledgeropen']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
