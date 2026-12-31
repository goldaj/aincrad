"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l1294'
SCENE='L1294'
ROW={'origin': 'L1294', 'entrance_id': '301294', 'model': 'Logette5', 'sx': '1.497401357', 'sy': '1.055199981', 'sz': '1.529026270', 'shell_width': '13.967759855', 'shell_depth': '9.638981606', 'ground_storey_height': '4.272504722', 'upper_storey_height': '3.493767136', 'storeys': '2', 'door_width': '2.764202904', 'door_height': '3.035810345', 'door_local_x': '4.502685880', 'threshold_x': '2570.040618091', 'threshold_z': '3838.802736283', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette de la lecture partagée du soir', 'Logette de la lecture partagée du soir', 'amis lisent chacun un récit', 'evening_readers', 'volumes', 'effets', 'lanternes', '324f3b', '6cba94', '855674', 'bce8d9', '756556', 'vie']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
