"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03479'
SCENE='E03479'
ROW={'origin': 'E03479', 'entrance_id': '103479', 'model': 'Cite11', 'sx': '1.028333377', 'sy': '1.094746590', 'sz': '1.133620659', 'shell_width': '17.111467398', 'shell_depth': '11.608275545', 'ground_storey_height': '3.931235003', 'upper_storey_height': '3.404661894', 'storeys': '3', 'door_width': '2.324033433', 'door_height': '3.001795149', 'door_local_x': '0.000000000', 'threshold_x': '4005.901495514', 'threshold_z': '2042.872371826', 'outward_x': '-0.227161242', 'outward_z': '0.973857161'}
PROFILE=['Cercle des joueurs de plateau à arabesques', 'Cercle des joueurs de plateau à arabesques', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_arabesques', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:gameboard:scale']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
