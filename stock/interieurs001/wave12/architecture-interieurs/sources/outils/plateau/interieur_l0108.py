"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0108'
SCENE='L0108'
ROW={'origin': 'L0108', 'entrance_id': '300108', 'model': 'Logette5', 'sx': '1.364106461', 'sy': '0.994899988', 'sz': '1.271442121', 'shell_width': '12.724385064', 'shell_depth': '8.015171132', 'ground_storey_height': '4.028350052', 'upper_storey_height': '3.294113861', 'storeys': '2', 'door_width': '2.518140526', 'door_height': '2.862327266', 'door_local_x': '4.101868127', 'threshold_x': '2947.043126788', 'threshold_z': '4185.776050840', 'outward_x': '0.004188334', 'outward_z': '-0.999991229'}
PROFILE=['Foyer des textures de bois', 'Foyer des textures de bois', 'apprenti en échantillons de menuiserie', 'wood_textures', 'formes', 'réserve', 'plans', '365454', '639aad', 'a1786a', 'add3e0', '757354', 'vie']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
