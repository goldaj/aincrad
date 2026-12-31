"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0281'
SCENE='L0281'
ROW={'origin': 'L0281', 'entrance_id': '300281', 'model': 'Logette2', 'sx': '1.248932646', 'sy': '0.948400021', 'sz': '1.308446812', 'shell_width': '11.650043721', 'shell_depth': '8.248448704', 'ground_storey_height': '3.840071683', 'upper_storey_height': '3.140152468', 'storeys': '3', 'door_width': '2.305529664', 'door_height': '2.728546859', 'door_local_x': '3.755540466', 'threshold_x': '2762.884048568', 'threshold_z': '3485.421307745', 'outward_x': '0.407533397', 'outward_z': '-0.913190303'}
PROFILE=['Logette : Anneaux à rideaux', 'Anneaux à rideaux', 'artisan voisin spécialisé en anneaux à rideaux', 'rings', 'cordes', 'réserve', 'textile', '4a606f', '6c91ad', '956265', 'b6cde3', '6b7554', 'atelier']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
