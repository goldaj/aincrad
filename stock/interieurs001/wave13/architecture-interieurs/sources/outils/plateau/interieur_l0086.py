"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0086'
SCENE='L0086'
ROW={'origin': 'L0086', 'entrance_id': '300086', 'model': 'Logette1', 'sx': '1.359523416', 'sy': '1.073699951', 'sz': '1.287941337', 'shell_width': '12.681634420', 'shell_depth': '8.119182186', 'ground_storey_height': '4.347411102', 'upper_storey_height': '3.555020538', 'storeys': '2', 'door_width': '2.509680225', 'door_height': '3.089034760', 'door_local_x': '-4.088086911', 'threshold_x': '3056.317336364', 'threshold_z': '4343.839824386', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer du voyageur qui rentre', 'Foyer du voyageur qui rentre', 'aventurier range objets de voyage inertes', 'return_travel', 'sacs', 'effets', 'souvenirs', '374d58', '688cb2', '6e5547', 'bccbe8', '657556', 'vie']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
