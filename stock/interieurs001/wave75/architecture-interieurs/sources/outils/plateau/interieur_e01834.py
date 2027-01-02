"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01834'
SCENE='E01834'
ROW={'origin': 'E01834', 'entrance_id': '101834', 'model': 'Cite11', 'sx': '1.353333316', 'sy': '0.970385015', 'sz': '0.857758602', 'shell_width': '22.519466380', 'shell_depth': '8.783448080', 'ground_storey_height': '3.484652589', 'upper_storey_height': '3.017897397', 'storeys': '3', 'door_width': '3.058533294', 'door_height': '2.660795711', 'door_local_x': '0.000000000', 'threshold_x': '4496.672067337', 'threshold_z': '1721.967270813', 'outward_x': '-0.236329417', 'outward_z': '0.971672994'}
PROFILE=['Maison des jardins de jeux de haut étage', 'Maison des jardins de jeux de haut étage', 'occupants partagent herbier et jetons', 'maison_des_jardins_de_jeux_de_haut_étage', 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:planter:gameboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
