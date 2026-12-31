"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l1335'
SCENE='L1335'
ROW={'origin': 'L1335', 'entrance_id': '301335', 'model': 'Logette3', 'sx': '1.222306848', 'sy': '0.989600003', 'sz': '1.251909256', 'shell_width': '11.401678274', 'shell_depth': '7.892035950', 'ground_storey_height': '4.006890411', 'upper_storey_height': '3.276565609', 'storeys': '3', 'door_width': '2.256378441', 'door_height': '2.847079208', 'door_local_x': '0.000000000', 'threshold_x': '3013.899903711', 'threshold_z': '3671.533962494', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette : Coffrets de souvenirs écrits', 'Coffrets de souvenirs écrits', 'artisan voisin spécialisé en coffrets de souvenirs écrits', 'memorybox', 'lettres', 'réserve', 'volumes', '787650', 'adac6c', '6a85a1', 'e1e3b6', '715475', 'atelier']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
