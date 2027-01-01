"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03801'
SCENE='E03801'
ROW={'origin': 'E03801', 'entrance_id': '103801', 'model': 'Cite11', 'sx': '1.222222233', 'sy': '0.998187542', 'sz': '1.261206855', 'shell_width': '20.337777950', 'shell_depth': '12.914758197', 'ground_storey_height': '3.584491463', 'upper_storey_height': '3.104363256', 'storeys': '3', 'door_width': '2.762222246', 'door_height': '2.737030240', 'door_local_x': '0.000000000', 'threshold_x': '3343.317723236', 'threshold_z': '2117.433041992', 'outward_x': '-0.344151359', 'outward_z': '0.938914183'}
PROFILE=['Atelier des petits jeux de logique', 'Atelier des petits jeux de logique', 'occupants partagent jetons et plans', 'atelier_des_petits_jeux_de_logique', 'jetons', 'effets', 'plans', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:gameboard:scale']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
