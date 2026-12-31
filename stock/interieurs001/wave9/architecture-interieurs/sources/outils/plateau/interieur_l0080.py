"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0080'
SCENE='L0080'
ROW={'origin': 'L0080', 'entrance_id': '300080', 'model': 'Logette0', 'sx': '1.348565927', 'sy': '1.011700034', 'sz': '1.300581526', 'shell_width': '12.579422964', 'shell_depth': '8.198865937', 'ground_storey_height': '4.096373438', 'upper_storey_height': '3.349738813', 'storeys': '3', 'door_width': '2.489452701', 'door_height': '2.910660998', 'door_local_x': '0.000000000', 'threshold_x': '3135.055610982', 'threshold_z': '2562.163355326', 'outward_x': '-0.473473056', 'outward_z': '-0.880808302'}
PROFILE=['Logette : Balances de comptoir', 'Balances de comptoir', 'artisan voisin spécialisé en balances de comptoir', 'scale', 'pots', 'réserve', 'formes', '606644', 'aebd75', '627095', 'd7e3b6', '755472', 'atelier']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
