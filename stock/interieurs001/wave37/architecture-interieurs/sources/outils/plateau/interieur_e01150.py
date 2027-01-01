"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01150'
SCENE='E01150'
ROW={'origin': 'E01150', 'entrance_id': '101150', 'model': 'Cite3', 'sx': '0.911111121', 'sy': '1.072081804', 'sz': '0.999137952', 'shell_width': '15.160889060', 'shell_depth': '10.231172631', 'ground_storey_height': '3.849845759', 'upper_storey_height': '3.334174411', 'storeys': '3', 'door_width': '2.059111134', 'door_height': '2.939648307', 'door_local_x': '0.000000000', 'threshold_x': '3405.758401794', 'threshold_z': '1567.739811707', 'outward_x': '0.590042145', 'outward_z': '-0.807372446'}
PROFILE=['Atelier des chandeliers de lecture', 'Atelier des chandeliers de lecture', 'occupants partagent formes et volumes', 'atelier_des_chandeliers_de_lecture', 'formes', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:candlestand:bookrest']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
