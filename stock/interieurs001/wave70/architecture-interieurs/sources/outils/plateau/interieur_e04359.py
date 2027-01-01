"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04359'
SCENE='E04359'
ROW={'origin': 'E04359', 'entrance_id': '104359', 'model': 'Cite0', 'sx': '1.301666680', 'sy': '0.991995811', 'sz': '1.118103431', 'shell_width': '21.659733555', 'shell_depth': '11.449379129', 'ground_storey_height': '3.798351962', 'upper_storey_height': '3.085106974', 'storeys': '2', 'door_width': '2.941766697', 'door_height': '2.720052515', 'door_local_x': '0.000000000', 'threshold_x': '4960.129600220', 'threshold_z': '2207.261283569', 'outward_x': '-0.660394929', 'outward_z': '-0.750918463'}
PROFILE=['Atelier des cloches à reliefs décoratifs', 'Atelier des cloches à reliefs décoratifs', 'occupants partagent formes et graphique', 'atelier_des_cloches_à_reliefs_décoratifs', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:bell:tilemodel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
