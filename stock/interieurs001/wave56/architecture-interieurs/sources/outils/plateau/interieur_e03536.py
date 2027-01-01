"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03536'
SCENE='E03536'
ROW={'origin': 'E03536', 'entrance_id': '103536', 'model': 'Cite4', 'sx': '1.099444449', 'sy': '1.046045661', 'sz': '0.916379319', 'shell_width': '18.294755637', 'shell_depth': '9.383724226', 'ground_storey_height': '4.005308836', 'upper_storey_height': '3.253202006', 'storeys': '2', 'door_width': '2.484744456', 'door_height': '2.868257202', 'door_local_x': '0.000000000', 'threshold_x': '4786.606087952', 'threshold_z': '2046.986518860', 'outward_x': '-0.456942698', 'outward_z': '-0.889496133'}
PROFILE=['Cercle des joueurs de plateau à motifs', 'Cercle des joueurs de plateau à motifs', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_motifs', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:gameboard:tilemodel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
