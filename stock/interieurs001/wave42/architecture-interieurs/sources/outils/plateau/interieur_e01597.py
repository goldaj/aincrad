"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01597'
SCENE='E01597'
ROW={'origin': 'E01597', 'entrance_id': '101597', 'model': 'Cite1', 'sx': '1.165555510', 'sy': '1.025998831', 'sz': '0.974137932', 'shell_width': '19.394843685', 'shell_depth': '9.975172422', 'ground_storey_height': '3.834157631', 'upper_storey_height': '3.190856364', 'storeys': '3', 'door_width': '2.634155452', 'door_height': '2.813288794', 'door_local_x': '0.000000000', 'threshold_x': '3680.702168427', 'threshold_z': '1669.797173767', 'outward_x': '0.365364236', 'outward_z': '-0.930864638'}
PROFILE=['Foyer des jardiniers de passage', 'Foyer des jardiniers de passage', 'occupants partagent herbier et carte', 'foyer_des_jardiniers_de_passage', 'herbier', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:rake:routeboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
