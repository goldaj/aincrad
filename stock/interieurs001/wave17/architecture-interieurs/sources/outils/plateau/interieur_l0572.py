"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0572'
SCENE='L0572'
ROW={'origin': 'L0572', 'entrance_id': '300572', 'model': 'Logette0', 'sx': '1.034665898', 'sy': '1.014000058', 'sz': '1.125362521', 'shell_width': '9.651363497', 'shell_depth': '7.094285331', 'ground_storey_height': '4.105686236', 'upper_storey_height': '3.357354193', 'storeys': '3', 'door_width': '1.909993248', 'door_height': '2.917278167', 'door_local_x': '0.000000000', 'threshold_x': '2152.336947073', 'threshold_z': '3371.208241369', 'outward_x': '0.923879574', 'outward_z': '-0.382683332'}
PROFILE=['Foyer des affaires avant le départ', 'Foyer des affaires avant le départ', 'voyageur prépare étuis et gourdes', 'departure_things', 'sacs', 'effets', 'pots', '574b41', '988776', '8a815f', 'e3dac6', '463b33', 'chestdesk:clasp:bottle']
INDEX=16
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
