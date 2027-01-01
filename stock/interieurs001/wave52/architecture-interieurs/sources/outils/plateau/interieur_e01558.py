"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01558'
SCENE='E01558'
ROW={'origin': 'E01558', 'entrance_id': '101558', 'model': 'Cite8', 'sx': '1.382777779', 'sy': '1.026434660', 'sz': '0.837068950', 'shell_width': '23.009422236', 'shell_depth': '8.571586045', 'ground_storey_height': '3.930218313', 'upper_storey_height': '3.192211792', 'storeys': '2', 'door_width': '3.125077780', 'door_height': '2.814483838', 'door_local_x': '0.000000000', 'threshold_x': '3032.075370636', 'threshold_z': '1661.397247925', 'outward_x': '0.519220835', 'outward_z': '-0.854640114'}
PROFILE=['Foyer des pépiniéristes de balcon', 'Foyer des pépiniéristes de balcon', 'occupants partagent herbier et formes', 'foyer_des_pépiniéristes_de_balcon', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:rake']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
