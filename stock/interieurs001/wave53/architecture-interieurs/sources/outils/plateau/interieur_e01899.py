"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01899'
SCENE='E01899'
ROW={'origin': 'E01899', 'entrance_id': '101899', 'model': 'Cite10', 'sx': '0.768888910', 'sy': '0.956899047', 'sz': '1.201724192', 'shell_width': '12.794311468', 'shell_depth': '12.305655725', 'ground_storey_height': '3.857260058', 'upper_storey_height': '2.975956036', 'storeys': '2', 'door_width': '1.737688937', 'door_height': '2.623817187', 'door_local_x': '0.000000000', 'threshold_x': '4392.692844238', 'threshold_z': '1738.270017090', 'outward_x': '-0.314820863', 'outward_z': '0.949151107'}
PROFILE=['Foyer des horticulteurs de cour', 'Foyer des horticulteurs de cour', 'occupants partagent herbier et formes', 'foyer_des_horticulteurs_de_cour', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
