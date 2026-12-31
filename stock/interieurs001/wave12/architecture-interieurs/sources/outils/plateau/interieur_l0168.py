"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0168'
SCENE='L0168'
ROW={'origin': 'L0168', 'entrance_id': '300168', 'model': 'Logette1', 'sx': '1.333261975', 'sy': '1.000499964', 'sz': '1.273190890', 'shell_width': '12.436667706', 'shell_depth': '8.026195368', 'ground_storey_height': '4.051024353', 'upper_storey_height': '3.312655380', 'storeys': '2', 'door_width': '2.461201607', 'door_height': '2.878438396', 'door_local_x': '-4.009118760', 'threshold_x': '3498.811466386', 'threshold_z': '4369.615057711', 'outward_x': '0.977008387', 'outward_z': '-0.213200871'}
PROFILE=['Foyer du tri des rubans', 'Foyer du tri des rubans', 'amateur de textiles rangés', 'ribbon_sort', 'textile', 'réserve', 'cordes', '5d3c42', 'bd726c', '6a9ca1', 'e0b1ad', '545d75', 'vie']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
