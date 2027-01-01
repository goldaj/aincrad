"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00482'
SCENE='E00482'
ROW={'origin': 'E00482', 'entrance_id': '100482', 'model': 'Cite7', 'sx': '1.336111078', 'sy': '1.154988289', 'sz': '1.209482794', 'shell_width': '22.232888340', 'shell_depth': '12.385103808', 'ground_storey_height': '4.147562945', 'upper_storey_height': '3.592013578', 'storeys': '3', 'door_width': '3.019611037', 'door_height': '3.166977888', 'door_local_x': '0.000000000', 'threshold_x': '3345.691065521', 'threshold_z': '1393.528686523', 'outward_x': '-0.342184145', 'outward_z': '0.939632913'}
PROFILE=['Salle des jeux à jetons de terre cuite', 'Salle des jeux à jetons de terre cuite', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_terre_cuite', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:gameboard:slate']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
