"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l1333'
SCENE='L1333'
ROW={'origin': 'L1333', 'entrance_id': '301333', 'model': 'Logette4', 'sx': '1.239976883', 'sy': '1.046599984', 'sz': '1.246778488', 'shell_width': '11.566504364', 'shell_depth': '7.859691589', 'ground_storey_height': '4.237683336', 'upper_storey_height': '3.465292548', 'storeys': '3', 'door_width': '2.288997326', 'door_height': '3.011068154', 'door_local_x': '0.000000000', 'threshold_x': '3106.540039062', 'threshold_z': '3748.889806732', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette du coffre des souvenirs', 'Logette du coffre des souvenirs', 'famille conserve petits objets de voyage', 'memory_chest', 'souvenirs', 'effets', 'volumes', '574b41', '988776', '87697e', 'e8e0d2', '463b33', 'shelf:memorybox:bell']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
