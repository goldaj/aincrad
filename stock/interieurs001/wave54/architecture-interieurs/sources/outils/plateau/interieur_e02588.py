"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02588'
SCENE='E02588'
ROW={'origin': 'E02588', 'entrance_id': '102588', 'model': 'Cite6', 'sx': '0.917222205', 'sy': '1.034367323', 'sz': '1.243965514', 'shell_width': '15.262577487', 'shell_depth': '12.738206861', 'ground_storey_height': '4.169534679', 'upper_storey_height': '3.216882374', 'storeys': '2', 'door_width': '2.072922183', 'door_height': '2.836235199', 'door_local_x': '0.000000000', 'threshold_x': '2337.800478821', 'threshold_z': '1869.101541138', 'outward_x': '-0.549460356', 'outward_z': '0.835519789'}
PROFILE=['Cercle des joueurs de plateau tactique', 'Cercle des joueurs de plateau tactique', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_tactique', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:gameboard:measure']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
