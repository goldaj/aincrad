"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03529'
SCENE='E03529'
ROW={'origin': 'E03529', 'entrance_id': '103529', 'model': 'Cite0', 'sx': '0.711111099', 'sy': '0.992014825', 'sz': '0.926724163', 'shell_width': '11.832888684', 'shell_depth': '9.489655426', 'ground_storey_height': '3.798424766', 'upper_storey_height': '3.085166107', 'storeys': '2', 'door_width': '1.607111083', 'door_height': '2.720104651', 'door_local_x': '0.000000000', 'threshold_x': '2137.068813705', 'threshold_z': '2045.038083191', 'outward_x': '0.174679379', 'outward_z': '-0.984625368'}
PROFILE=['Cercle des herbes de balcon', 'Cercle des herbes de balcon', 'occupants partagent herbier et formes', 'cercle_des_herbes_de_balcon', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:planter:rake']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
