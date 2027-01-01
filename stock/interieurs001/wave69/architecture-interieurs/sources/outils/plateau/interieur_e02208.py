"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02208'
SCENE='E02208'
ROW={'origin': 'E02208', 'entrance_id': '102208', 'model': 'Cite8', 'sx': '0.932777756', 'sy': '1.048452258', 'sz': '1.147413787', 'shell_width': '15.521421860', 'shell_depth': '11.749517178', 'ground_storey_height': '4.014523696', 'upper_storey_height': '3.260686523', 'storeys': '2', 'door_width': '2.108077729', 'door_height': '2.874856092', 'door_local_x': '0.000000000', 'threshold_x': '1192.395581360', 'threshold_z': '1797.353128052', 'outward_x': '0.545663247', 'outward_z': '0.838004547'}
PROFILE=['Maison des jardiniers amateurs de lecture', 'Maison des jardiniers amateurs de lecture', 'occupants partagent herbier et lettres', 'maison_des_jardiniers_amateurs_de_lecture', 'herbier', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:bookrest']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
