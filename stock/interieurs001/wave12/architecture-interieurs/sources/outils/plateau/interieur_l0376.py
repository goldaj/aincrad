"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0376'
SCENE='L0376'
ROW={'origin': 'L0376', 'entrance_id': '300376', 'model': 'Logette0', 'sx': '1.248657042', 'sy': '1.014400005', 'sz': '1.246049588', 'shell_width': '11.647472890', 'shell_depth': '7.855096602', 'ground_storey_height': '4.107305622', 'upper_storey_height': '3.358678418', 'storeys': '3', 'door_width': '2.305020900', 'door_height': '2.918428815', 'door_local_x': '0.000000000', 'threshold_x': '2393.118000957', 'threshold_z': '4235.203046023', 'outward_x': '-0.923879433', 'outward_z': '-0.382683672'}
PROFILE=['Foyer de la boutique des graines', 'Foyer de la boutique des graines', 'artisan de rangements pour graines', 'garden_stock', 'herbier', 'réserve', 'pots', '4c5d3c', '74ad63', '6a4c73', 'b9e0ad', '755467', 'vie']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
