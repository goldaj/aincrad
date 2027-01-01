"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00487'
SCENE='E00487'
ROW={'origin': 'E00487', 'entrance_id': '100487', 'model': 'Cite6', 'sx': '0.900555518', 'sy': '0.944301963', 'sz': '1.152586208', 'shell_width': '14.985243816', 'shell_depth': '11.802482766', 'ground_storey_height': '3.806481212', 'upper_storey_height': '2.936779104', 'storeys': '2', 'door_width': '2.035255470', 'door_height': '2.589275982', 'door_local_x': '0.000000000', 'threshold_x': '2388.838728027', 'threshold_z': '1384.930308228', 'outward_x': '0.591168886', 'outward_z': '-0.806547797'}
PROFILE=['Cercle des joueurs de tuiles', 'Cercle des joueurs de tuiles', 'occupants partagent jetons et graphique', 'cercle_des_joueurs_de_tuiles', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:gameboard:tilemodel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
