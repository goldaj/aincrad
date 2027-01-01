"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01658'
SCENE='E01658'
ROW={'origin': 'E01658', 'entrance_id': '101658', 'model': 'Cite5', 'sx': '1.033888896', 'sy': '0.985245883', 'sz': '0.942241383', 'shell_width': '17.203911233', 'shell_depth': '9.648551762', 'ground_storey_height': '3.681863867', 'upper_storey_height': '3.064114698', 'storeys': '3', 'door_width': '2.336588905', 'door_height': '2.701544212', 'door_local_x': '0.000000000', 'threshold_x': '1372.025958557', 'threshold_z': '1681.398510437', 'outward_x': '0.679057028', 'outward_z': '-0.734085522'}
PROFILE=['Bureau des copistes de plans de jardin', 'Bureau des copistes de plans de jardin', 'occupants partagent lettres et herbier', 'bureau_des_copistes_de_plans_de_jardin', 'lettres', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:quillstand:rake']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
