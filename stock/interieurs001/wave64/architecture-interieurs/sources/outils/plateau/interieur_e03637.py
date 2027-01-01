"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03637'
SCENE='E03637'
ROW={'origin': 'E03637', 'entrance_id': '103637', 'model': 'Cite4', 'sx': '1.354444477', 'sy': '1.070733070', 'sz': '1.040517243', 'shell_width': '22.537956100', 'shell_depth': '10.654896570', 'ground_storey_height': '4.099836926', 'upper_storey_height': '3.329979849', 'storeys': '2', 'door_width': '3.061044518', 'door_height': '2.935950079', 'door_local_x': '0.000000000', 'threshold_x': '1367.230396271', 'threshold_z': '2083.106240540', 'outward_x': '-0.394102308', 'outward_z': '0.919066576'}
PROFILE=['Cercle des joueurs de plateau à reliefs de jardin', 'Cercle des joueurs de plateau à reliefs de jardin', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_reliefs_de_jardin', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:gameboard:bottle']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
