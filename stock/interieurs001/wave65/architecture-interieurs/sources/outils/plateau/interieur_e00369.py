"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00369'
SCENE='E00369'
ROW={'origin': 'E00369', 'entrance_id': '100369', 'model': 'Cite11', 'sx': '0.771111091', 'sy': '1.059028745', 'sz': '1.103448296', 'shell_width': '12.831288558', 'shell_depth': '11.299310551', 'ground_storey_height': '3.802972222', 'upper_storey_height': '3.293579396', 'storeys': '3', 'door_width': '1.742711066', 'door_height': '2.903856818', 'door_local_x': '0.000000000', 'threshold_x': '3339.509686279', 'threshold_z': '1358.133256226', 'outward_x': '-0.339887178', 'outward_z': '0.940466218'}
PROFILE=['Salle des jeux à jetons de terre polie', 'Salle des jeux à jetons de terre polie', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_terre_polie', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:gameboard:slate']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
