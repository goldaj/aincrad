"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01074'
SCENE='E01074'
ROW={'origin': 'E01074', 'entrance_id': '101074', 'model': 'Cite10', 'sx': '1.086666621', 'sy': '0.984976232', 'sz': '0.897413793', 'shell_width': '18.082132570', 'shell_depth': '9.189517243', 'ground_storey_height': '3.970439191', 'upper_storey_height': '3.063276082', 'storeys': '2', 'door_width': '2.455866563', 'door_height': '2.700804828', 'door_local_x': '0.000000000', 'threshold_x': '2344.273291245', 'threshold_z': '1556.164257202', 'outward_x': '0.094282071', 'outward_z': '0.995545524'}
PROFILE=['Salon des lecteurs jardiniers', 'Salon des lecteurs jardiniers', 'occupants partagent lettres et herbier', 'salon_des_lecteurs_jardiniers', 'lettres', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:bookrest:herbariumopen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
