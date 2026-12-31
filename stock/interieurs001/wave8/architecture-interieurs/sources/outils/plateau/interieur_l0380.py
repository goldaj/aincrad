"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0380'
SCENE='L0380'
ROW={'origin': 'L0380', 'entrance_id': '300380', 'model': 'Logette1', 'sx': '1.251138962', 'sy': '0.943199992', 'sz': '1.232281951', 'shell_width': '11.670624239', 'shell_depth': '7.768305418', 'ground_storey_height': '3.819016768', 'upper_storey_height': '3.122935174', 'storeys': '2', 'door_width': '2.309602524', 'door_height': '2.713586378', 'door_local_x': '-3.762174859', 'threshold_x': '3449.603380081', 'threshold_z': '4029.979111733', 'outward_x': '-0.923879430', 'outward_z': '0.382683680'}
PROFILE=['Logette des plateaux de fruits de fête', 'Fruits de fête', 'artisan de contenants pour fruits décoratifs', 'plateaux_fruits', 'fruits', 'desserte', 'tasses', '73474c', 'c77577', '649062', 'e3bab6', '595775', 'atelier']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
