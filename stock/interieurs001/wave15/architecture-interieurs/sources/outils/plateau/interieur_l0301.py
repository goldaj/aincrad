"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0301'
SCENE='L0301'
ROW={'origin': 'L0301', 'entrance_id': '300301', 'model': 'Logette3', 'sx': '1.260535479', 'sy': '1.077900052', 'sz': '1.286125183', 'shell_width': '11.758274944', 'shell_depth': '8.107733154', 'ground_storey_height': '4.364417311', 'upper_storey_height': '3.568927072', 'storeys': '3', 'door_width': '2.326948493', 'door_height': '3.101118450', 'door_local_x': '0.000000000', 'threshold_x': '2632.203768921', 'threshold_z': '4501.575196637', 'outward_x': '1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des liens et coutures', 'Logette des liens et coutures', 'artisan des liens de tissu et attaches', 'textile_knots', 'textile', 'effets', 'cordes', '574b41', '988776', '87697e', 'e8e0d2', '463b33', 'bench:shuttle:rings']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
