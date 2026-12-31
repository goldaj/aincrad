"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0397'
SCENE='L0397'
ROW={'origin': 'L0397', 'entrance_id': '300397', 'model': 'Logette2', 'sx': '1.218690354', 'sy': '1.000200033', 'sz': '1.237786802', 'shell_width': '11.367943620', 'shell_depth': '7.803007997', 'ground_storey_height': '4.049809934', 'upper_storey_height': '3.311662310', 'storeys': '3', 'door_width': '2.249702393', 'door_height': '2.877575495', 'door_local_x': '3.664601894', 'threshold_x': '2372.916569865', 'threshold_z': '4575.551868391', 'outward_x': '-0.999634099', 'outward_z': '-0.027049374'}
PROFILE=['Logette des boîtes de pigments fictifs', 'Pigments fictifs', 'artisan de boîtes d’échantillons décoratifs', 'pigments_boites', 'formes', 'réserve', 'fioles', '6a5042', 'b88e6c', '4b6e5a', 'e3cfb6', '675775', 'atelier']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
