"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9 import construire as build,lancer
CLE='l0142'
SCENE='L0142'
ROW={'origin': 'L0142', 'entrance_id': '300142', 'model': 'Logette3', 'sx': '1.300471296', 'sy': '1.033100009', 'sz': '1.317496811', 'shell_width': '12.130796246', 'shell_depth': '8.305499897', 'ground_storey_height': '4.183021936', 'upper_storey_height': '3.420594130', 'storeys': '3', 'door_width': '2.400670012', 'door_height': '2.972228726', 'door_local_x': '0.000000000', 'threshold_x': '3422.070774342', 'threshold_z': '2901.950797483', 'outward_x': '-0.978508954', 'outward_z': '0.206204333'}
PROFILE=['Foyer du carnet d’apprentissage', 'Foyer du carnet d’apprentissage', 'famille pratique la copie et le dessin', 'learning_notes', 'graphique', 'effets', 'plumes', '735741', 'b18b5f', '6c8390', 'e9dfcf', '59422f', 'desk:slate:quillstand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
