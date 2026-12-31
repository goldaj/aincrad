"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e03907'
SCENE='E03907'
ROW={'origin': 'E03907', 'entrance_id': '103907', 'model': 'Cite9', 'sx': '0.977222209', 'sy': '0.993769407', 'sz': '1.222413818', 'shell_width': '16.260977556', 'shell_depth': '12.517517495', 'ground_storey_height': '3.713716275', 'upper_storey_height': '3.090622857', 'storeys': '3', 'door_width': '2.208522192', 'door_height': '2.724915715', 'door_local_x': '0.000000000', 'threshold_x': '4404.334761810', 'threshold_z': '2137.732398682', 'outward_x': '-0.345953306', 'outward_z': '0.938251731'}
PROFILE=['Foyer des puzzle-makers du quartier', 'Puzzles du quartier', "groupe d'amis fabriquant des puzzles inertes", 'puzzles_axes', 'formes', 'tables', 'boites', '61483d', 'b69672', '7b678a', 'eadbbf', '5c7e71', 'salon']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
