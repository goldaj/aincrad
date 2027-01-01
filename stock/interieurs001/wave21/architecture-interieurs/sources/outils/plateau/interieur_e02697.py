"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02697'
SCENE='E02697'
ROW={'origin': 'E02697', 'entrance_id': '102697', 'model': 'Cite11', 'sx': '0.720000014', 'sy': '1.140197515', 'sz': '1.256034473', 'shell_width': '11.980800228', 'shell_depth': '12.861793002', 'ground_storey_height': '4.094449278', 'upper_storey_height': '3.546014273', 'storeys': '3', 'door_width': '1.627200031', 'door_height': '3.126421587', 'door_local_x': '0.000000000', 'threshold_x': '4380.818670349', 'threshold_z': '1889.033491211', 'outward_x': '-0.410718836', 'outward_z': '0.911762051'}
PROFILE=['Maison des archives de famille', 'Maison des archives de famille', 'habitants conservent registres et souvenirs', 'archives_famille', 'volumes', 'effets', 'souvenirs', '735741', 'b18b5f', '87697e', 'e9dfcf', '59422f', 'chestdesk:ledgeropen:memorybox']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
