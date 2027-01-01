"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01736'
SCENE='E01736'
ROW={'origin': 'E01736', 'entrance_id': '101736', 'model': 'Cite5', 'sx': '1.328333359', 'sy': '0.961810708', 'sz': '1.050862065', 'shell_width': '22.103467097', 'shell_depth': '10.760827543', 'ground_storey_height': '3.594286616', 'upper_storey_height': '2.991231302', 'storeys': '3', 'door_width': '3.002033392', 'door_height': '2.637284961', 'door_local_x': '0.000000000', 'threshold_x': '3436.041342239', 'threshold_z': '1693.532844849', 'outward_x': '-0.194919143', 'outward_z': '-0.980819315'}
PROFILE=['Foyer des toupies des salles de lecture', 'Foyer des toupies des salles de lecture', 'occupants partagent jetons et lettres', 'foyer_des_toupies_des_salles_de_lecture', 'jetons', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:top:quillstand']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
