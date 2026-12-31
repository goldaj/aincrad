"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e03741'
SCENE='E03741'
ROW={'origin': 'E03741', 'entrance_id': '103741', 'model': 'Cite11', 'sx': '1.230555536', 'sy': '1.022704244', 'sz': '1.130172459', 'shell_width': '20.476444126', 'shell_depth': '11.572965977', 'ground_storey_height': '3.672530939', 'upper_storey_height': '3.180610198', 'storeys': '3', 'door_width': '2.781055512', 'door_height': '2.804255036', 'door_local_x': '0.000000000', 'threshold_x': '3054.717493286', 'threshold_z': '2095.037457886', 'outward_x': '0.298541105', 'outward_z': '-0.954396777'}
PROFILE=["Salon des jeux d'adresse calme", 'Jeux d’adresse calme', 'amis jouant aux figurines et points', 'table_figures', 'pions', 'bancs', 'formes', '634b3b', 'a7916b', '7d4667', 'd7d0bc', '536b68', 'salon']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
