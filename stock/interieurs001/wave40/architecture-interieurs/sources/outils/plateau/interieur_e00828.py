"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00828'
SCENE='E00828'
ROW={'origin': 'E00828', 'entrance_id': '100828', 'model': 'Cite8', 'sx': '1.073888880', 'sy': '1.025405049', 'sz': '0.844827604', 'shell_width': '17.869510959', 'shell_depth': '8.651034666', 'ground_storey_height': '3.926275934', 'upper_storey_height': '3.189009703', 'storeys': '2', 'door_width': '2.426988868', 'door_height': '2.811660645', 'door_local_x': '0.000000000', 'threshold_x': '2592.253953094', 'threshold_z': '1494.088026123', 'outward_x': '0.491055833', 'outward_z': '0.871128101'}
PROFILE=['Atelier des pièces de dames', 'Atelier des pièces de dames', 'occupants partagent jetons et graphique', 'atelier_des_pièces_de_dames', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:gameboard:top']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
