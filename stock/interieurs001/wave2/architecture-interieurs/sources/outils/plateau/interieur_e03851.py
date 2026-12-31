"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e03851'
SCENE='E03851'
ROW={'origin': 'E03851', 'entrance_id': '103851', 'model': 'Cite4', 'sx': '1.413333306', 'sy': '0.960708380', 'sz': '1.048275860', 'shell_width': '23.517866212', 'shell_depth': '10.734344803', 'ground_storey_height': '3.678552386', 'upper_storey_height': '2.987803061', 'storeys': '2', 'door_width': '3.194133272', 'door_height': '2.634262377', 'door_local_x': '0.000000000', 'threshold_x': '4383.568063660', 'threshold_z': '2117.029007263', 'outward_x': '0.327547744', 'outward_z': '-0.944834628'}
PROFILE=['Foyer des lecteurs des chemins', 'Lecteurs des chemins', 'amis et familles qui préparent des promenades', 'carte_pliante', 'carte', 'coffres', 'plans', '685443', 'b4a07e', '737c58', 'dfd8bd', '8f6462', 'cabinet']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
