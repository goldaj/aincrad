"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l1231'
SCENE='L1231'
ROW={'origin': 'L1231', 'entrance_id': '301231', 'model': 'Logette4', 'sx': '1.564176743', 'sy': '1.064000010', 'sz': '1.520672416', 'shell_width': '14.590640658', 'shell_depth': '9.586318910', 'ground_storey_height': '4.308136042', 'upper_storey_height': '3.522904035', 'storeys': '3', 'door_width': '2.887470267', 'door_height': '3.061128030', 'door_local_x': '0.000000000', 'threshold_x': '2484.988766748', 'threshold_z': '3803.229246229', 'outward_x': '0.991300646', 'outward_z': '-0.131616982'}
PROFILE=['Logette : Boîtes à herbes', 'Boîtes à herbes', 'artisan voisin spécialisé en boîtes à herbes', 'herbbox', 'herbier', 'réserve', 'pots', '785c50', 'b58670', '537e77', 'e3c6b6', '5b5475', 'atelier']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
