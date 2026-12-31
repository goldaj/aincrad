"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0156'
SCENE='L0156'
ROW={'origin': 'L0156', 'entrance_id': '300156', 'model': 'Logette1', 'sx': '1.343215955', 'sy': '0.993700027', 'sz': '1.267680550', 'shell_width': '12.529518427', 'shell_depth': '7.991458185', 'ground_storey_height': '4.023491411', 'upper_storey_height': '3.290140791', 'storeys': '2', 'door_width': '2.479576653', 'door_height': '2.858874979', 'door_local_x': '-4.039050376', 'threshold_x': '3388.281110443', 'threshold_z': '3335.500289761', 'outward_x': '-0.923879303', 'outward_z': '-0.382683988'}
PROFILE=['Logette des plans de petites maisons', 'Logette des plans de petites maisons', 'apprenti dessinateur du quartier', 'small_house_plans', 'plans', 'réserve', 'maquette', '504166', '9b67b5', '7ca16a', 'cfade0', '54755f', 'vie']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
