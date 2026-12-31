"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l1326'
SCENE='L1326'
ROW={'origin': 'L1326', 'entrance_id': '301326', 'model': 'Logette3', 'sx': '1.473603249', 'sy': '1.043599963', 'sz': '1.469985485', 'shell_width': '13.745771103', 'shell_depth': '9.266788498', 'ground_storey_height': '4.225536251', 'upper_storey_height': '3.455359478', 'storeys': '3', 'door_width': '2.720271597', 'door_height': '3.002437094', 'door_local_x': '0.000000000', 'threshold_x': '2606.090669640', 'threshold_z': '2790.689941497', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Foyer des planches de mémoire', 'Foyer des planches de mémoire', 'famille qui conserve récits et images', 'memoir_boards', 'lettres', 'réserve', 'graphique', '416658', '63ada6', 'a16a70', 'ade0db', '756754', 'vie']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
