"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1277'
SCENE='L1277'
ROW={'origin': 'L1277', 'entrance_id': '301277', 'model': 'Logette1', 'sx': '1.579200625', 'sy': '1.021800041', 'sz': '1.467583895', 'shell_width': '14.730783434', 'shell_depth': '9.251648872', 'ground_storey_height': '4.137268367', 'upper_storey_height': '3.383179936', 'storeys': '2', 'door_width': '2.915204355', 'door_height': '2.939718719', 'door_local_x': '-4.748656281', 'threshold_x': '2749.448609344', 'threshold_z': '4036.785736546', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des préparatifs de collation', 'Logette des préparatifs de collation', 'habitants disposent vaisselle et pain', 'preparatifs_collation', 'pain', 'effets', 'tasses', '735741', 'b18b5f', '8a815f', 'e3dac6', '59422f', 'counter:bottle:breadboard']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
