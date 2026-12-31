"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0151'
SCENE='L0151'
ROW={'origin': 'L0151', 'entrance_id': '300151', 'model': 'Logette0', 'sx': '1.290318350', 'sy': '1.052500010', 'sz': '1.321393261', 'shell_width': '12.036089570', 'shell_depth': '8.330063120', 'ground_storey_height': '4.261572539', 'upper_storey_height': '3.484827532', 'storeys': '3', 'door_width': '2.381927674', 'door_height': '3.028042527', 'door_local_x': '0.000000000', 'threshold_x': '3402.786366819', 'threshold_z': '3820.078296381', 'outward_x': '-0.199709722', 'outward_z': '-0.979855105'}
PROFILE=['Logette des compositions florales', 'Logette des compositions florales', 'amateur de petits bouquets décoratifs', 'floral_boxes', 'pots', 'réserve', 'herbier', '363b54', '665ea6', '858a5b', 'b2ade0', '5c7554', 'vie']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
