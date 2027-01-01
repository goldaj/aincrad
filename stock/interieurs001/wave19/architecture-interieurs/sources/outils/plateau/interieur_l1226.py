"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1226'
SCENE='L1226'
ROW={'origin': 'L1226', 'entrance_id': '301226', 'model': 'Logette0', 'sx': '1.546856642', 'sy': '1.009799957', 'sz': '1.541081309', 'shell_width': '14.429078754', 'shell_depth': '9.714976574', 'ground_storey_height': '4.088680027', 'upper_storey_height': '3.343447659', 'storeys': '3', 'door_width': '2.855497361', 'door_height': '2.905194477', 'door_local_x': '0.000000000', 'threshold_x': '3089.636164057', 'threshold_z': '3887.570069947', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des guides de plantes', 'Foyer des guides de plantes', 'amateurs partagent notes et graines', 'guides_plantes', 'herbier', 'effets', 'volumes', '63503c', 'a48764', '6f728a', 'ded9ca', '504033', 'desk:herbbox:bookrest']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
