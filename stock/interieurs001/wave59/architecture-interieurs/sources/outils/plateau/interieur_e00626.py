"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00626'
SCENE='E00626'
ROW={'origin': 'E00626', 'entrance_id': '100626', 'model': 'Cite0', 'sx': '0.995555575', 'sy': '1.058032036', 'sz': '0.899999997', 'shell_width': '16.566044760', 'shell_depth': '9.215999974', 'ground_storey_height': '4.051204665', 'upper_storey_height': '3.290479631', 'storeys': '2', 'door_width': '2.249955598', 'door_height': '2.901123842', 'door_local_x': '0.000000000', 'threshold_x': '2418.290647278', 'threshold_z': '1427.498148804', 'outward_x': '0.592575697', 'outward_z': '-0.805514769'}
PROFILE=['Cercle des lecteurs de contes de cuisine', 'Cercle des lecteurs de contes de cuisine', 'occupants partagent lettres et formes', 'cercle_des_lecteurs_de_contes_de_cuisine', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:bookrest:breadboard']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
