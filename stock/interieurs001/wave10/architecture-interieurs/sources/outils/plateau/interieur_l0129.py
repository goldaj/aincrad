"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0129'
SCENE='L0129'
ROW={'origin': 'L0129', 'entrance_id': '300129', 'model': 'Logette5', 'sx': '1.306345055', 'sy': '1.089800000', 'sz': '1.316740949', 'shell_width': '12.185586676', 'shell_depth': '8.300734941', 'ground_storey_height': '4.412600201', 'upper_storey_height': '3.608327801', 'storeys': '2', 'door_width': '2.411512972', 'door_height': '3.135354601', 'door_local_x': '3.928179581', 'threshold_x': '3171.100752498', 'threshold_z': '3526.811694365', 'outward_x': '0.531250884', 'outward_z': '-0.847214552'}
PROFILE=['Logette des réunions de voisinage', 'Réunions de voisinage', 'petit salon où organiser les tâches du quartier', 'meeting', 'lettres', 'dossiers', 'carte', '556043', '7f9e62', '8374a8', 'c8e3b6', '755467', 'vie']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
