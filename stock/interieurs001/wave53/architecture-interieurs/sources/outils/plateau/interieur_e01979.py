"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01979'
SCENE='E01979'
ROW={'origin': 'E01979', 'entrance_id': '101979', 'model': 'Cite1', 'sx': '0.935555533', 'sy': '1.039834142', 'sz': '1.206034493', 'shell_width': '15.567644071', 'shell_depth': '12.349793206', 'ground_storey_height': '3.885860188', 'upper_storey_height': '3.233884181', 'storeys': '3', 'door_width': '2.114355505', 'door_height': '2.851225217', 'door_local_x': '0.000000000', 'threshold_x': '2369.905383492', 'threshold_z': '1744.511182251', 'outward_x': '-0.072019695', 'outward_z': '-0.997403210'}
PROFILE=['Bureau des pesées des semences séchées', 'Bureau des pesées des semences séchées', 'occupants partagent formes et herbier', 'bureau_des_pesées_des_semences_séchées', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:scale:seedbox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
