"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03551'
SCENE='E03551'
ROW={'origin': 'E03551', 'entrance_id': '103551', 'model': 'Cite2', 'sx': '0.700555553', 'sy': '1.040381908', 'sz': '0.846551725', 'shell_width': '11.657244406', 'shell_depth': '8.668689663', 'ground_storey_height': '4.193779473', 'upper_storey_height': '3.235587735', 'storeys': '2', 'door_width': '1.583255550', 'door_height': '2.852727193', 'door_local_x': '0.000000000', 'threshold_x': '1433.225489807', 'threshold_z': '2050.872687683', 'outward_x': '0.386550010', 'outward_z': '-0.922268448'}
PROFILE=['Maison des petits objets de voyage', 'Objets de voyage', 'familles et amis avec objets personnels', 'objets_compartiments', 'souvenirs', 'réserve', 'sacs', '6a5145', 'b39b7c', '6f798c', 'eadbc3', '8b6656', 'axes']
INDEX=16
EXTENSION=True
DIVIDERS=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION,DIVIDERS)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
