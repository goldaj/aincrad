"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0193'
SCENE='L0193'
ROW={'origin': 'L0193', 'entrance_id': '300193', 'model': 'Logette5', 'sx': '1.266944485', 'sy': '0.996100008', 'sz': '1.328033553', 'shell_width': '11.818058157', 'shell_depth': '8.371923517', 'ground_storey_height': '4.033208934', 'upper_storey_height': '3.298087128', 'storeys': '2', 'door_width': '2.338779519', 'door_height': '2.865779724', 'door_local_x': '3.809702067', 'threshold_x': '2449.838092904', 'threshold_z': '2815.135615730', 'outward_x': '0.955741622', 'outward_z': '0.294207328'}
PROFILE=['Logette : Jardinières de fenêtre', 'Jardinières de fenêtre', 'artisan voisin spécialisé en jardinières de fenêtre', 'planter', 'pots', 'réserve', 'fruits', '5f7850', '83ad6c', '524c73', 'c3e3b6', '755463', 'atelier']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
