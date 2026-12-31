"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0327'
SCENE='L0327'
ROW={'origin': 'L0327', 'entrance_id': '300327', 'model': 'Logette1', 'sx': '1.253680349', 'sy': '0.973399997', 'sz': '1.280857585', 'shell_width': '11.694330292', 'shell_depth': '8.074526214', 'ground_storey_height': '3.941296587', 'upper_storey_height': '3.222927389', 'storeys': '2', 'door_width': '2.314293924', 'door_height': '2.800471791', 'door_local_x': '-3.769816808', 'threshold_x': '2211.327949638', 'threshold_z': '4135.591011211', 'outward_x': '-0.595384140', 'outward_z': '0.803441177'}
PROFILE=['Logette des supports de vases', 'Supports de vases', 'artisan de petits supports de décoration', 'supports_vases', 'pots', 'étagères', 'formes', '3d3c61', '7e75c7', '6e4e4b', 'c0b6e3', '57755d', 'atelier']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
