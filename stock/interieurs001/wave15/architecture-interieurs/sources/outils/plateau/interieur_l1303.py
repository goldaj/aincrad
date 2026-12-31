"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l1303'
SCENE='L1303'
ROW={'origin': 'L1303', 'entrance_id': '301303', 'model': 'Logette5', 'sx': '1.537255406', 'sy': '1.069599986', 'sz': '1.470918417', 'shell_width': '14.339518431', 'shell_depth': '9.272669701', 'ground_storey_height': '4.330810344', 'upper_storey_height': '3.541445554', 'storeys': '2', 'door_width': '2.837773480', 'door_height': '3.077239160', 'door_local_x': '4.622527007', 'threshold_x': '2570.223774082', 'threshold_z': '3816.092499225', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des chandelles et lettres', 'Foyer des chandelles et lettres', 'habitants lisent et conservent correspondances', 'candle_letters', 'lettres', 'effets', 'bougies', '6a5546', 'ac9674', '65766c', 'e3dac6', '554437', 'desk:candlestand:quillstand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
