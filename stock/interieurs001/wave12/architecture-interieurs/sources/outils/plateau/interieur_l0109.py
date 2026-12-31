"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0109'
SCENE='L0109'
ROW={'origin': 'L0109', 'entrance_id': '300109', 'model': 'Logette1', 'sx': '1.361268633', 'sy': '1.038300037', 'sz': '1.274088706', 'shell_width': '12.697913808', 'shell_depth': '8.031855201', 'ground_storey_height': '4.204076851', 'upper_storey_height': '3.437811424', 'storeys': '2', 'door_width': '2.512901896', 'door_height': '2.987189208', 'door_local_x': '-4.093334779', 'threshold_x': '2398.706524805', 'threshold_z': '2822.790501597', 'outward_x': '0.923879446', 'outward_z': '0.382683641'}
PROFILE=['Logette des couvertures de carnets', 'Logette des couvertures de carnets', 'artisan de reliure domestique', 'notebook_covers', 'volumes', 'réserve', 'textile', '3c545d', '678bb5', '73614c', 'adc5e0', '6f7554', 'vie']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
