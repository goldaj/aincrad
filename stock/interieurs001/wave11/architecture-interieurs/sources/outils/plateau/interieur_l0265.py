"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0265'
SCENE='L0265'
ROW={'origin': 'L0265', 'entrance_id': '300265', 'model': 'Logette1', 'sx': '1.319241116', 'sy': '0.998799980', 'sz': '1.244113307', 'shell_width': '12.305881133', 'shell_depth': '7.842890290', 'ground_storey_height': '4.044141118', 'upper_storey_height': '3.307026733', 'storeys': '2', 'door_width': '2.435319101', 'door_height': '2.873547542', 'door_local_x': '-3.966958037', 'threshold_x': '2267.127771467', 'threshold_z': '4275.876505470', 'outward_x': '0.600280895', 'outward_z': '0.799789252'}
PROFILE=['Cabinet des semences de saison', 'Cabinet des semences de saison', 'jardinier qui classe semences et étiquettes', 'season_seed', 'herbier', 'réserve', 'pots', '66414e', '9c575b', '486b56', 'e3acb3', '546075', 'vie']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
