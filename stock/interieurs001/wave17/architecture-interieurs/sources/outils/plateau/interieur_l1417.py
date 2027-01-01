"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1417'
SCENE='L1417'
ROW={'origin': 'L1417', 'entrance_id': '301417', 'model': 'Logette0', 'sx': '1.138802052', 'sy': '0.998799980', 'sz': '1.181102037', 'shell_width': '10.622745537', 'shell_depth': '7.445667244', 'ground_storey_height': '4.044141118', 'upper_storey_height': '3.307026733', 'storeys': '3', 'door_width': '2.102228587', 'door_height': '2.873547542', 'door_local_x': '0.000000000', 'threshold_x': '2662.684392941', 'threshold_z': '3349.830079342', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des croquis du petit jardin', 'Foyer des croquis du petit jardin', 'habitants conçoivent décor de fleurs', 'garden_sketches', 'plans', 'effets', 'herbier', '735741', 'b18b5f', '9a7567', 'e5dcc9', '59422f', 'framed:slate:planter']
INDEX=18
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
