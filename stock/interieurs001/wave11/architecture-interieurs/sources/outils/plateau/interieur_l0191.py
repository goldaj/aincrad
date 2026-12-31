"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0191'
SCENE='L0191'
ROW={'origin': 'L0191', 'entrance_id': '300191', 'model': 'Logette1', 'sx': '1.301244458', 'sy': '1.049999952', 'sz': '1.294100589', 'shell_width': '12.138008308', 'shell_depth': '8.158010113', 'ground_storey_height': '4.251449807', 'upper_storey_height': '3.476549842', 'storeys': '2', 'door_width': '2.402097270', 'door_height': '3.020849863', 'door_local_x': '-3.912842086', 'threshold_x': '2887.868917688', 'threshold_z': '4322.814160505', 'outward_x': '-0.997211276', 'outward_z': '-0.074630223'}
PROFILE=['Logette des attaches de besace', 'Logette des attaches de besace', 'artisan de réparations de besaces', 'bag_repairs', 'sacs', 'réserve', 'cordes', '364454', '57639c', '826357', 'acb9e3', '637554', 'vie']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
