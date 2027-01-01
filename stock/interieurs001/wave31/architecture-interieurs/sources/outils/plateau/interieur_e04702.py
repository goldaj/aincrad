"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04702'
SCENE='E04702'
ROW={'origin': 'E04702', 'entrance_id': '104702', 'model': 'Cite5', 'sx': '1.112777807', 'sy': '1.116123796', 'sz': '1.049137905', 'shell_width': '18.516622708', 'shell_depth': '10.743172149', 'ground_storey_height': '4.170954624', 'upper_storey_height': '3.471145004', 'storeys': '3', 'door_width': '2.514877844', 'door_height': '3.060411447', 'door_local_x': '0.000000000', 'threshold_x': '2240.829661255', 'threshold_z': '2271.181557617', 'outward_x': '-0.567843747', 'outward_z': '0.823136367'}
PROFILE=['Atelier des tracés de bordures', 'Atelier des tracés de bordures', 'occupants partagent graphique et formes', 'atelier_des_tracés_de_bordures', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:moulding:slate']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
