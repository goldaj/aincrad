"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03942'
SCENE='E03942'
ROW={'origin': 'E03942', 'entrance_id': '103942', 'model': 'Cite3', 'sx': '0.712777753', 'sy': '1.151077747', 'sz': '0.871551729', 'shell_width': '11.860621811', 'shell_depth': '8.924689706', 'ground_storey_height': '4.133520191', 'upper_storey_height': '3.579851794', 'storeys': '3', 'door_width': '1.610877722', 'door_height': '3.156255183', 'door_local_x': '0.000000000', 'threshold_x': '4193.137143555', 'threshold_z': '2144.467101440', 'outward_x': '-0.345789562', 'outward_z': '0.938312090'}
PROFILE=['Atelier des chandeliers de lecture', 'Atelier des chandeliers de lecture', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_lecture', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:candlestand:writingcase']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
