"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02700'
SCENE='E02700'
ROW={'origin': 'E02700', 'entrance_id': '102700', 'model': 'Cite1', 'sx': '1.362777816', 'sy': '1.049354911', 'sz': '1.035344849', 'shell_width': '22.676622858', 'shell_depth': '10.601931249', 'ground_storey_height': '3.921439302', 'upper_storey_height': '3.263493773', 'storeys': '3', 'door_width': '3.079877864', 'door_height': '2.877331166', 'door_local_x': '0.000000000', 'threshold_x': '1654.219635620', 'threshold_z': '1879.036298828', 'outward_x': '-0.492423557', 'outward_z': '-0.870355698'}
PROFILE=['Cercle des joueurs de plateau à ornements', 'Cercle des joueurs de plateau à ornements', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_ornements', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:gameboard:scale']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
