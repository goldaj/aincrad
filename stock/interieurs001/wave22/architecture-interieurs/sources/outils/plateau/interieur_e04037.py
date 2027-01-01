"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04037'
SCENE='E04037'
ROW={'origin': 'E04037', 'entrance_id': '104037', 'model': 'Cite2', 'sx': '1.437777821', 'sy': '0.991747439', 'sz': '1.013793117', 'shell_width': '23.924622940', 'shell_depth': '10.381241514', 'ground_storey_height': '3.997733926', 'upper_storey_height': '3.084334535', 'storeys': '2', 'door_width': '3.249377875', 'door_height': '2.719371477', 'door_local_x': '0.000000000', 'threshold_x': '2207.695727997', 'threshold_z': '2161.917483826', 'outward_x': '-0.216609991', 'outward_z': '0.976258220'}
PROFILE=['Cercle des maquettes d escalier civil', 'Cercle des maquettes d escalier civil', 'apprentis bâtisseurs étudient supports', 'maquettes_escalier_civil', 'maquette', 'effets', 'formes', '574b41', '988776', '8a815f', 'e5dcc9', '463b33', 'steppedbench:modelarch:measure']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
