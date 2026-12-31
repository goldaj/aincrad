"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l1247'
SCENE='L1247'
ROW={'origin': 'L1247', 'entrance_id': '301247', 'model': 'Logette4', 'sx': '1.582817793', 'sy': '0.944500029', 'sz': '1.491218686', 'shell_width': '14.764524372', 'shell_depth': '9.400642597', 'ground_storey_height': '3.824280618', 'upper_storey_height': '3.127239596', 'storeys': '3', 'door_width': '2.921881646', 'door_height': '2.717326584', 'door_local_x': '0.000000000', 'threshold_x': '2763.889894206', 'threshold_z': '3447.219600576', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette du carnet familial', 'Logette du carnet familial', 'foyer qui garde lettres et souvenirs', 'family_memories', 'lettres', 'réserve', 'volumes', '416642', '5ba372', '8e6799', 'ace3ba', '755654', 'vie']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
