"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l1245'
SCENE='L1245'
ROW={'origin': 'L1245', 'entrance_id': '301245', 'model': 'Logette3', 'sx': '1.573765397', 'sy': '1.073899984', 'sz': '1.500831723', 'shell_width': '14.680083624', 'shell_depth': '9.461243183', 'ground_storey_height': '4.348221037', 'upper_storey_height': '3.555682848', 'storeys': '3', 'door_width': '2.905170923', 'door_height': '3.089610255', 'door_local_x': '0.000000000', 'threshold_x': '2650.234283701', 'threshold_z': '3636.439941499', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette : Planches à pain', 'Planches à pain', 'artisan voisin spécialisé en planches à pain', 'breadboard', 'pain', 'réserve', 'tasses', '665644', 'bd9b75', '5b878a', 'e3d1b6', '635475', 'atelier']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
