"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04505'
SCENE='E04505'
ROW={'origin': 'E04505', 'entrance_id': '104505', 'model': 'Cite1', 'sx': '0.965555553', 'sy': '1.064498663', 'sz': '1.223275850', 'shell_width': '16.066844410', 'shell_depth': '12.526344708', 'ground_storey_height': '3.978031503', 'upper_storey_height': '3.310590842', 'storeys': '3', 'door_width': '2.182155551', 'door_height': '2.918855334', 'door_local_x': '0.000000000', 'threshold_x': '1327.961685028', 'threshold_z': '2230.181737671', 'outward_x': '0.345134403', 'outward_z': '-0.938553272'}
PROFILE=['Salle des plans de passerelles pour copistes', 'Salle des plans de passerelles pour copistes', 'occupants partagent carte et lettres', 'salle_des_plans_de_passerelles_pour_copistes', 'carte', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:bridge:quillstand']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
