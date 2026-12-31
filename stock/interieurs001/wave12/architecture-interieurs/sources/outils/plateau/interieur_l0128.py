"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0128'
SCENE='L0128'
ROW={'origin': 'L0128', 'entrance_id': '300128', 'model': 'Logette4', 'sx': '1.306345079', 'sy': '1.088299990', 'sz': '1.316740973', 'shell_width': '12.185586900', 'shell_depth': '8.300735092', 'ground_storey_height': '4.406526658', 'upper_storey_height': '3.603361266', 'storeys': '3', 'door_width': '2.411513016', 'door_height': '3.131039070', 'door_local_x': '0.000000000', 'threshold_x': '3151.761668538', 'threshold_z': '3560.236956308', 'outward_x': '-0.531250327', 'outward_z': '0.847214902'}
PROFILE=['Foyer des carillons miniatures', 'Foyer des carillons miniatures', 'artisan de clochettes décoratives', 'mini_chimes', 'formes', 'réserve', 'cordes', '415266', '6c7abd', '7e7753', 'adb6e0', '657554', 'vie']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
