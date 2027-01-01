"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02920'
SCENE='E02920'
ROW={'origin': 'E02920', 'entrance_id': '102920', 'model': 'Cite3', 'sx': '1.294444462', 'sy': '0.951122582', 'sz': '0.972413786', 'shell_width': '21.539555842', 'shell_depth': '9.957517167', 'ground_storey_height': '3.415481192', 'upper_storey_height': '2.957991230', 'storeys': '3', 'door_width': '2.925444483', 'door_height': '2.607978120', 'door_local_x': '0.000000000', 'threshold_x': '1521.849903564', 'threshold_z': '1921.205892639', 'outward_x': '-0.492119731', 'outward_z': '-0.870527524'}
PROFILE=['Cercle des joueurs de plateau à reliefs floraux', 'Cercle des joueurs de plateau à reliefs floraux', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_reliefs_floraux', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:gameboard:scale']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
