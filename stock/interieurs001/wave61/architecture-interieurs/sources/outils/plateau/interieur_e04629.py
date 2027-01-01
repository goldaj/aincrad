"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04629'
SCENE='E04629'
ROW={'origin': 'E04629', 'entrance_id': '104629', 'model': 'Cite3', 'sx': '0.937777768', 'sy': '1.075469732', 'sz': '1.034482771', 'shell_width': '15.604622065', 'shell_depth': '10.593103579', 'ground_storey_height': '3.862011809', 'upper_storey_height': '3.344710867', 'storeys': '3', 'door_width': '2.119377756', 'door_height': '2.948938006', 'door_local_x': '0.000000000', 'threshold_x': '1675.229751129', 'threshold_z': '2250.486371155', 'outward_x': '-0.287026177', 'outward_z': '-0.957922739'}
PROFILE=['Maison des nettoyeurs de coffres de fête', 'Maison des nettoyeurs de coffres de fête', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_coffres_de_fête', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:breadboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
