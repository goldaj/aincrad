"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01901'
SCENE='E01901'
ROW={'origin': 'E01901', 'entrance_id': '101901', 'model': 'Cite9', 'sx': '0.819999983', 'sy': '1.006786466', 'sz': '0.895689646', 'shell_width': '13.644799716', 'shell_depth': '9.171861980', 'ground_storey_height': '3.762361022', 'upper_storey_height': '3.131105908', 'storeys': '3', 'door_width': '1.853199961', 'door_height': '2.760608489', 'door_local_x': '0.000000000', 'threshold_x': '1710.924521484', 'threshold_z': '1737.007858582', 'outward_x': '0.493790111', 'outward_z': '0.869581121'}
PROFILE=['Atelier des bougeoirs de lecture', 'Atelier des bougeoirs de lecture', 'occupants partagent formes et volumes', 'atelier_des_bougeoirs_de_lecture', 'formes', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:candlestand:bookrest']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
