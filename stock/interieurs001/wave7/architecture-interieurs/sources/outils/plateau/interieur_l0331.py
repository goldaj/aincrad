"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0331'
SCENE='L0331'
ROW={'origin': 'L0331', 'entrance_id': '300331', 'model': 'Logette2', 'sx': '1.242378221', 'sy': '1.082000017', 'sz': '1.289041521', 'shell_width': '11.588904046', 'shell_depth': '8.126117748', 'ground_storey_height': '4.381018070', 'upper_storey_height': '3.582502057', 'storeys': '3', 'door_width': '2.293430196', 'door_height': '3.112914049', 'door_local_x': '3.735831311', 'threshold_x': '3092.279522364', 'threshold_z': '4143.424476833', 'outward_x': '0.984503107', 'outward_z': '-0.175367133'}
PROFILE=['Atelier des paniers de petites plantes', 'Paniers de plantes', 'artisan de contenants pour petites plantes', 'paniers_plantes', 'herbier', 'étagères', 'pots', '3d5363', '6882b0', '855b70', 'b6c8e3', '647556', 'atelier']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
