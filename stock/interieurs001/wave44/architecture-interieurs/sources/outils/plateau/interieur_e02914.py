"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02914'
SCENE='E02914'
ROW={'origin': 'E02914', 'entrance_id': '102914', 'model': 'Cite11', 'sx': '1.057222231', 'sy': '1.038636088', 'sz': '0.947413773', 'shell_width': '17.592177928', 'shell_depth': '9.701517036', 'ground_storey_height': '3.729742193', 'upper_storey_height': '3.230158235', 'storeys': '3', 'door_width': '2.389322243', 'door_height': '2.847940154', 'door_local_x': '0.000000000', 'threshold_x': '3336.401006012', 'threshold_z': '1919.687142029', 'outward_x': '-0.166768747', 'outward_z': '-0.985996037'}
PROFILE=['Maison des scribes de botanistes', 'Maison des scribes de botanistes', 'occupants partagent lettres et herbier', 'maison_des_scribes_de_botanistes', 'lettres', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:quillstand:herbariumopen']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
