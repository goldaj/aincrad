"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0457'
SCENE='L0457'
ROW={'origin': 'L0457', 'entrance_id': '300457', 'model': 'Logette0', 'sx': '1.143874204', 'sy': '1.000900030', 'sz': '1.129374842', 'shell_width': '10.670058571', 'shell_depth': '7.119579005', 'ground_storey_height': '4.052644222', 'upper_storey_height': '3.313980000', 'storeys': '3', 'door_width': '2.111591780', 'door_height': '2.879589387', 'door_local_x': '0.000000000', 'threshold_x': '3186.008578554', 'threshold_z': '3897.854249161', 'outward_x': '-0.382683033', 'outward_z': '-0.923879698'}
PROFILE=['Logette de la vaisselle ornementale', 'Logette de la vaisselle ornementale', 'artisan des plateaux de table', 'table_craft', 'tasses', 'effets', 'formes', '6a5546', 'ac9674', '8a815f', 'e3dac6', '554437', 'counter:breadboard:bottle']
INDEX=13
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
