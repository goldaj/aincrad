"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l1269'
SCENE='L1269'
ROW={'origin': 'L1269', 'entrance_id': '301269', 'model': 'Logette3', 'sx': '1.577666759', 'sy': '1.038200021', 'sz': '1.477897763', 'shell_width': '14.716475533', 'shell_depth': '9.316667500', 'ground_storey_height': '4.203671884', 'upper_storey_height': '3.437480269', 'storeys': '3', 'door_width': '2.912372838', 'door_height': '2.986901460', 'door_local_x': '0.000000000', 'threshold_x': '2990.107177734', 'threshold_z': '3648.708382578', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des petits fruits séchés', 'Fruits séchés', 'artisan de paniers de fruits décoratifs', 'fruits_seches', 'fruits', 'étagères', 'pots', '5e633d', 'aac775', '5b7c85', 'd4e3b6', '75566d', 'atelier']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
