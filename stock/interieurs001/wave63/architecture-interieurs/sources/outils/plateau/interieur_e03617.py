"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03617'
SCENE='E03617'
ROW={'origin': 'E03617', 'entrance_id': '103617', 'model': 'Cite5', 'sx': '0.996111119', 'sy': '1.109706402', 'sz': '1.128448306', 'shell_width': '16.575289024', 'shell_depth': '11.555310654', 'ground_storey_height': '4.146972824', 'upper_storey_height': '3.451186910', 'storeys': '3', 'door_width': '2.251211130', 'door_height': '3.042814954', 'door_local_x': '0.000000000', 'threshold_x': '4373.736120148', 'threshold_z': '2077.745102539', 'outward_x': '-0.371043718', 'outward_z': '0.928615399'}
PROFILE=['Cercle des joueurs de plateau à contours gravés', 'Cercle des joueurs de plateau à contours gravés', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_contours_gravés', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:gameboard:scale']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
