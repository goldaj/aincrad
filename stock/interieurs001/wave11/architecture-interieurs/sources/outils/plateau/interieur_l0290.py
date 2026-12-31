"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0290'
SCENE='L0290'
ROW={'origin': 'L0290', 'entrance_id': '300290', 'model': 'Logette1', 'sx': '1.305797387', 'sy': '0.949500024', 'sz': '1.246599130', 'shell_width': '12.180478028', 'shell_depth': '7.858560915', 'ground_storey_height': '3.844525598', 'upper_storey_height': '3.143794581', 'storeys': '2', 'door_width': '2.410501977', 'door_height': '2.731711570', 'door_local_x': '-3.926532743', 'threshold_x': '2283.098171801', 'threshold_z': '3979.804777141', 'outward_x': '0.651171731', 'outward_z': '-0.758930416'}
PROFILE=['Foyer des bâtisseurs miniatures', 'Foyer des bâtisseurs miniatures', 'famille qui fabrique modèles de pont', 'bridge_home', 'maquettes', 'réserve', 'plans', '5d413c', 'ab8360', '57827f', 'e3c3ac', '5b5475', 'vie']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
