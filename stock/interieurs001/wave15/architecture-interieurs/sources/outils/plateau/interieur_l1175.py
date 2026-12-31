"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l1175'
SCENE='L1175'
ROW={'origin': 'L1175', 'entrance_id': '301175', 'model': 'Logette1', 'sx': '1.600153208', 'sy': '1.009899974', 'sz': '1.532922029', 'shell_width': '14.926229122', 'shell_depth': '9.663540474', 'ground_storey_height': '4.089084994', 'upper_storey_height': '3.343778813', 'storeys': '2', 'door_width': '2.953882822', 'door_height': '2.905482225', 'door_local_x': '-4.811660696', 'threshold_x': '2586.861831706', 'threshold_z': '2846.758409243', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des récits de collection', 'Foyer des récits de collection', 'lecteur conserve ses récits personnels', 'collector_stories', 'volumes', 'effets', 'souvenirs', '594739', '9b826b', '6f728a', 'ded9ca', '44372c', 'shelf:bookrest:memorybox']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
