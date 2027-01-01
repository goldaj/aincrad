"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04602'
SCENE='E04602'
ROW={'origin': 'E04602', 'entrance_id': '104602', 'model': 'Cite0', 'sx': '0.884999996', 'sy': '1.046649098', 'sz': '0.894827598', 'shell_width': '14.726399928', 'shell_depth': '9.163034608', 'ground_storey_height': '4.007619398', 'upper_storey_height': '3.255078696', 'storeys': '2', 'door_width': '2.000099990', 'door_height': '2.869911828', 'door_local_x': '0.000000000', 'threshold_x': '1753.098974915', 'threshold_z': '2255.353546448', 'outward_x': '0.268247338', 'outward_z': '0.963350074'}
PROFILE=['Atelier des rubans de voyage', 'Atelier des rubans de voyage', 'occupants partagent textile et souvenirs', 'atelier_des_rubans_de_voyage', 'textile', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:shuttle:memorybox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
