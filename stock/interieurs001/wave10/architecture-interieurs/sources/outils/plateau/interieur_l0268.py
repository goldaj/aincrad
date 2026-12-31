"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0268'
SCENE='L0268'
ROW={'origin': 'L0268', 'entrance_id': '300268', 'model': 'Logette0', 'sx': '1.280857428', 'sy': '0.959200025', 'sz': '1.280009020', 'shell_width': '11.947838085', 'shell_depth': '8.069176865', 'ground_storey_height': '3.883800900', 'upper_storey_height': '3.175911281', 'storeys': '3', 'door_width': '2.364462811', 'door_height': '2.759618471', 'door_local_x': '0.000000000', 'threshold_x': '3479.119775539', 'threshold_z': '4201.889263071', 'outward_x': '0.218484320', 'outward_z': '0.975840459'}
PROFILE=['Logette des soirées autour du plateau', 'Soirées plateau', 'amis de jeux figuratifs sans pari', 'boardgame', 'tablier', 'jetons', 'tasses', '3f3d57', '8070b5', '7a7a54', 'c3b6e3', '547559', 'vie']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
