"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0293'
SCENE='L0293'
ROW={'origin': 'L0293', 'entrance_id': '300293', 'model': 'Logette3', 'sx': '1.318742394', 'sy': '0.983500004', 'sz': '1.232655525', 'shell_width': '12.301229055', 'shell_depth': '7.770660431', 'ground_storey_height': '3.982191515', 'upper_storey_height': '3.256368513', 'storeys': '3', 'door_width': '2.434398460', 'door_height': '2.829529511', 'door_local_x': '0.000000000', 'threshold_x': '2626.586257950', 'threshold_z': '4153.649902420', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette de l’herboriste des bouquets', 'Bouquets', 'artisan de bouquets ornementaux non médicinaux', 'floral', 'pots', 'fleurs', 'herbier', '5b4969', '9467a6', '7c9164', 'd9b6e3', '547569', 'vie']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
