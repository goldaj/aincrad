"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0538'
SCENE='L0538'
ROW={'origin': 'L0538', 'entrance_id': '300538', 'model': 'Logette1', 'sx': '1.086362429', 'sy': '1.007099986', 'sz': '1.122589012', 'shell_width': '10.133588738', 'shell_depth': '7.076801130', 'ground_storey_height': '4.077747844', 'upper_storey_height': '3.334508054', 'storeys': '2', 'door_width': '2.005425044', 'door_height': '2.897426660', 'door_local_x': '-3.266691824', 'threshold_x': '2449.400375860', 'threshold_z': '3434.839840733', 'outward_x': '0.242260742', 'outward_z': '-0.970211180'}
PROFILE=['Logette des maquettes de quartier', 'Logette des maquettes de quartier', 'apprenti bâtisseur conserve ses petits ponts', 'district_models', 'maquette', 'effets', 'plans', '574b41', '988776', '87697e', 'e8e0d2', '463b33', 'shelf:bridge:moulding']
INDEX=19
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
