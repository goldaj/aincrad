"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l1290'
SCENE='L1290'
ROW={'origin': 'L1290', 'entrance_id': '301290', 'model': 'Logette3', 'sx': '1.507360458', 'sy': '1.058099985', 'sz': '1.524604678', 'shell_width': '14.060658356', 'shell_depth': '9.611107891', 'ground_storey_height': '4.284246840', 'upper_storey_height': '3.503369051', 'storeys': '3', 'door_width': '2.782587406', 'door_height': '3.044153657', 'door_local_x': '0.000000000', 'threshold_x': '2541.117189165', 'threshold_z': '3958.864367929', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette : Supports de bougies', 'Supports de bougies', 'artisan voisin spécialisé en supports de bougies', 'candlestand', 'bougies', 'réserve', 'formes', '6f654a', 'a69667', '628795', 'e3dbb6', '6a5475', 'atelier']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
