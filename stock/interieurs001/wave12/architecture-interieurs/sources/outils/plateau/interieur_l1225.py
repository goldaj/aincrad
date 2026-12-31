"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l1225'
SCENE='L1225'
ROW={'origin': 'L1225', 'entrance_id': '301225', 'model': 'Logette4', 'sx': '1.598830819', 'sy': '1.098199964', 'sz': '1.492190242', 'shell_width': '14.913893881', 'shell_depth': '9.406767284', 'ground_storey_height': '4.446611652', 'upper_storey_height': '3.636140079', 'storeys': '3', 'door_width': '2.951441692', 'door_height': '3.159521295', 'door_local_x': '0.000000000', 'threshold_x': '3102.103517254', 'threshold_z': '3951.356674952', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer des jouets de voyage', 'Foyer des jouets de voyage', 'famille qui garde jouets de bois', 'travel_toys', 'pions', 'réserve', 'sacs', '365438', '6cbd87', '8a5b7a', 'ade0be', '755455', 'vie']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
