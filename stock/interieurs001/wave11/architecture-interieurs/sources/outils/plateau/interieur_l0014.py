"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0014'
SCENE='L0014'
ROW={'origin': 'L0014', 'entrance_id': '300014', 'model': 'Logette3', 'sx': '1.390517710', 'sy': '1.049100041', 'sz': '1.319518013', 'shell_width': '12.970749197', 'shell_depth': '8.318241554', 'ground_storey_height': '4.247806068', 'upper_storey_height': '3.473570237', 'storeys': '3', 'door_width': '2.566895692', 'door_height': '3.018260819', 'door_local_x': '0.000000000', 'threshold_x': '3176.437878382', 'threshold_z': '4364.700929050', 'outward_x': '0.058086633', 'outward_z': '-0.998311546'}
PROFILE=['Atelier des messages effaçables', 'Atelier des messages effaçables', 'artisan des panneaux effaçables du voisinage', 'notice_slates', 'graphique', 'réserve', 'plumes', '544136', '9c8457', '48676b', 'e3cdac', '615475', 'vie']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
