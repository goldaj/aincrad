"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1205'
SCENE='L1205'
ROW={'origin': 'L1205', 'entrance_id': '301205', 'model': 'Logette1', 'sx': '1.587535858', 'sy': '1.069900036', 'sz': '1.520409584', 'shell_width': '14.808534485', 'shell_depth': '9.584662018', 'ground_storey_height': '4.332025245', 'upper_storey_height': '3.542439019', 'storeys': '2', 'door_width': '2.930591194', 'door_height': '3.078102403', 'door_local_x': '-4.773720325', 'threshold_x': '2576.331095032', 'threshold_z': '3684.917631582', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette du tri des rubans', 'Logette du tri des rubans', 'habitant organise rubans et liens', 'tri_rubans', 'textile', 'effets', 'cordes', '594739', '9b826b', '87697e', 'e8e0d2', '44372c', 'bench:rings:shuttle']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
