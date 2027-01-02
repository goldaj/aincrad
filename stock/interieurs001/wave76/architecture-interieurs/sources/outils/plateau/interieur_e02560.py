"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02560'
SCENE='E02560'
ROW={'origin': 'E02560', 'entrance_id': '102560', 'model': 'Cite3', 'sx': '1.199444498', 'sy': '0.987008929', 'sz': '1.006896566', 'shell_width': '19.958756449', 'shell_depth': '10.310620838', 'ground_storey_height': '3.544349065', 'upper_storey_height': '3.069597770', 'storeys': '3', 'door_width': '2.710744566', 'door_height': '2.706378484', 'door_local_x': '0.000000000', 'threshold_x': '3034.695361290', 'threshold_z': '1853.995667725', 'outward_x': '-0.090111119', 'outward_z': '-0.995931718'}
PROFILE=['Atelier des carreaux pour allées de repos', 'Atelier des carreaux pour allées de repos', 'occupants partagent formes et herbier', 'atelier_des_carreaux_pour_allées_de_repos', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:tilemodel:rake']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
