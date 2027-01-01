"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04924'
SCENE='E04924'
ROW={'origin': 'E04924', 'entrance_id': '104924', 'model': 'Cite5', 'sx': '0.812222211', 'sy': '1.011054873', 'sz': '0.868103451', 'shell_width': '13.515377584', 'shell_depth': '8.889379334', 'ground_storey_height': '3.778312062', 'upper_storey_height': '3.144380656', 'storeys': '3', 'door_width': '1.835622196', 'door_height': '2.772312463', 'door_local_x': '0.000000000', 'threshold_x': '2472.124824219', 'threshold_z': '2300.178502808', 'outward_x': '0.635539345', 'outward_z': '-0.772068482'}
PROFILE=['Foyer des jardiniers de vergers nains', 'Foyer des jardiniers de vergers nains', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_vergers_nains', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:rake:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
