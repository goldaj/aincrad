"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0343'
SCENE='L0343'
ROW={'origin': 'L0343', 'entrance_id': '300343', 'model': 'Logette2', 'sx': '1.303488655', 'sy': '0.967299998', 'sz': '1.224039262', 'shell_width': '12.158942171', 'shell_depth': '7.716343506', 'ground_storey_height': '3.916597691', 'upper_storey_height': '3.202730293', 'storeys': '3', 'door_width': '2.406240057', 'door_height': '2.782922094', 'door_local_x': '3.919590385', 'threshold_x': '3428.890509083', 'threshold_z': '2493.867564337', 'outward_x': '0.627691620', 'outward_z': '-0.778462093'}
PROFILE=['Logette des attaches de carnet', 'Logette des attaches de carnet', 'artisan de petits fermoirs de lecture', 'book_attaches2', 'volumes', 'effets', 'cordes', '735741', 'b18b5f', '8b6656', 'e9dfcf', '59422f', 'bench:clasp:measure']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
