"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0251'
SCENE='L0251'
ROW={'origin': 'L0251', 'entrance_id': '300251', 'model': 'Logette4', 'sx': '1.272436910', 'sy': '1.070000052', 'sz': '1.297240599', 'shell_width': '11.869291498', 'shell_depth': '8.177804737', 'ground_storey_height': '4.332430212', 'upper_storey_height': '3.542770174', 'storeys': '3', 'door_width': '2.348918536', 'door_height': '3.078390151', 'door_local_x': '0.000000000', 'threshold_x': '2178.275500404', 'threshold_z': '3964.083370235', 'outward_x': '-0.530658850', 'outward_z': '0.847585503'}
PROFILE=['Foyer du peintre et du copiste', 'Foyer du peintre et du copiste', 'colocation de deux artisans de carnet', 'painter_scribe', 'graphique', 'effets', 'plumes', '3f3e5b', '675699', '747e56', 'bfb6e3', '517355', 'vie']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
