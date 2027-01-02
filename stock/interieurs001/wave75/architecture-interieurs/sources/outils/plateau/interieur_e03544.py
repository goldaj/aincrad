"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03544'
SCENE='E03544'
ROW={'origin': 'E03544', 'entrance_id': '103544', 'model': 'Cite11', 'sx': '1.308888871', 'sy': '0.978774369', 'sz': '0.982758622', 'shell_width': '21.779910811', 'shell_depth': '10.063448286', 'ground_storey_height': '3.514778758', 'upper_storey_height': '3.043988287', 'storeys': '3', 'door_width': '2.958088848', 'door_height': '2.683799319', 'door_local_x': '0.000000000', 'threshold_x': '3836.340031586', 'threshold_z': '2057.318914490', 'outward_x': '-0.236499002', 'outward_z': '0.971631732'}
PROFILE=['Maison des navettes pour tables de jeu', 'Maison des navettes pour tables de jeu', 'occupants partagent formes et jetons', 'maison_des_navettes_pour_tables_de_jeu', 'formes', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:shuttle:gameboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
