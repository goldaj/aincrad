"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03767'
SCENE='E03767'
ROW={'origin': 'E03767', 'entrance_id': '103767', 'model': 'Cite1', 'sx': '0.959999997', 'sy': '1.116109848', 'sz': '0.908620694', 'shell_width': '15.974399954', 'shell_depth': '9.304275908', 'ground_storey_height': '4.170902502', 'upper_storey_height': '3.471101627', 'storeys': '3', 'door_width': '2.169599994', 'door_height': '3.060373203', 'door_local_x': '0.000000000', 'threshold_x': '4732.785040131', 'threshold_z': '2100.889741211', 'outward_x': '-0.510542934', 'outward_z': '-0.859852262'}
PROFILE=['Foyer des aides de cuisine', 'Foyer des aides de cuisine', 'occupants partagent formes et lettres', 'foyer_des_aides_de_cuisine', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:breadboard:scale']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
