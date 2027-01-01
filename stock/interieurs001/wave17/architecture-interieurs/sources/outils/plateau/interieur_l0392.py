"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0392'
SCENE='L0392'
ROW={'origin': 'L0392', 'entrance_id': '300392', 'model': 'Logette4', 'sx': '1.237121314', 'sy': '0.985499978', 'sz': '1.233725711', 'shell_width': '11.539867613', 'shell_depth': '7.777406880', 'ground_storey_height': '3.990289411', 'upper_storey_height': '3.262990427', 'storeys': '3', 'door_width': '2.283725945', 'door_height': '2.835283437', 'door_local_x': '0.000000000', 'threshold_x': '2489.402372446', 'threshold_z': '2820.515406737', 'outward_x': '-0.707106420', 'outward_z': '-0.707107143'}
PROFILE=['Logette des livres et lettres', 'Logette des livres et lettres', 'couple conserve récits et messages', 'letters_reading', 'volumes', 'effets', 'lettres', '594739', '9b826b', '6c8390', 'e9dfcf', '44372c', 'shelf:bookrest:memorybox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
