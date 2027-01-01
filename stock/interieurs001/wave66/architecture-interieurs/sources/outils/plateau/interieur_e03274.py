"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03274'
SCENE='E03274'
ROW={'origin': 'E03274', 'entrance_id': '103274', 'model': 'Cite7', 'sx': '1.358333385', 'sy': '0.996366203', 'sz': '0.832758645', 'shell_width': '22.602667523', 'shell_depth': '8.527448520', 'ground_storey_height': '3.577951034', 'upper_storey_height': '3.098698891', 'storeys': '3', 'door_width': '3.069833450', 'door_height': '2.732036128', 'door_local_x': '0.000000000', 'threshold_x': '3764.976573410', 'threshold_z': '1991.405065308', 'outward_x': '0.261852307', 'outward_z': '-0.965107957'}
PROFILE=['Maison des jardiniers de réserves de graines', 'Maison des jardiniers de réserves de graines', 'occupants partagent herbier et formes', 'maison_des_jardiniers_de_réserves_de_graines', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:seedbox:bell']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
