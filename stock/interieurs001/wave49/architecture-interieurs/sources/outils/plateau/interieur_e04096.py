"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04096'
SCENE='E04096'
ROW={'origin': 'E04096', 'entrance_id': '104096', 'model': 'Cite7', 'sx': '1.116111097', 'sy': '1.062996149', 'sz': '1.042241384', 'shell_width': '18.572088654', 'shell_depth': '10.672551777', 'ground_storey_height': '3.817219171', 'upper_storey_height': '3.305918024', 'storeys': '3', 'door_width': '2.522411079', 'door_height': '2.914735441', 'door_local_x': '0.000000000', 'threshold_x': '702.444835510', 'threshold_z': '2163.053653564', 'outward_x': '0.608068887', 'outward_z': '-0.793884266'}
PROFILE=['Atelier des métiers de voyage', 'Atelier des métiers de voyage', 'occupants partagent formes et carte', 'atelier_des_métiers_de_voyage', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:routeboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
