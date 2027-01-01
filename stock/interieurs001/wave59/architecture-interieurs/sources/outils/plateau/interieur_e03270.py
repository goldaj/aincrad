"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03270'
SCENE='E03270'
ROW={'origin': 'E03270', 'entrance_id': '103270', 'model': 'Cite0', 'sx': '1.005555578', 'sy': '1.068439007', 'sz': '1.018965547', 'shell_width': '16.732444824', 'shell_depth': '10.434207200', 'ground_storey_height': '4.091052957', 'upper_storey_height': '3.322845311', 'storeys': '2', 'door_width': '2.272555607', 'door_height': '2.929659757', 'door_local_x': '0.000000000', 'threshold_x': '3431.710323563', 'threshold_z': '2000.145303955', 'outward_x': '0.176397591', 'outward_z': '0.984318998'}
PROFILE=['Cercle des joueurs de plateau à reliefs', 'Cercle des joueurs de plateau à reliefs', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_reliefs', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:gameboard:scale']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
