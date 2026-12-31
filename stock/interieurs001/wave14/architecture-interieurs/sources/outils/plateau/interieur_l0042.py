"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0042'
SCENE='L0042'
ROW={'origin': 'L0042', 'entrance_id': '300042', 'model': 'Logette5', 'sx': '1.358863367', 'sy': '1.048599958', 'sz': '1.319694419', 'shell_width': '12.675477485', 'shell_depth': '8.319353616', 'ground_storey_height': '4.245781232', 'upper_storey_height': '3.471914462', 'storeys': '2', 'door_width': '2.508461775', 'door_height': '3.016822080', 'door_local_x': '4.086102144', 'threshold_x': '3440.841490551', 'threshold_z': '4373.616904612', 'outward_x': '-0.923879706', 'outward_z': '0.382683014'}
PROFILE=['Logette des mesures du chantier', 'Logette des mesures du chantier', 'apprenti bâtisseur conserve modèles et mesures', 'build_measure', 'plans', 'effets', 'maquette', '4e5237', '96b063', '756595', 'd6e3b6', '73516d', 'vie']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
