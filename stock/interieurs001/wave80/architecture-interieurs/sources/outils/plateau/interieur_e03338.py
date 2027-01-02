"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03338'
SCENE='E03338'
ROW={'origin': 'E03338', 'entrance_id': '103338', 'model': 'Cite5', 'sx': '0.947777755', 'sy': '1.069495201', 'sz': '1.238793103', 'shell_width': '15.771021842', 'shell_depth': '12.685241376', 'ground_storey_height': '3.996703567', 'upper_storey_height': '3.326130075', 'storeys': '3', 'door_width': '2.141977726', 'door_height': '2.932555841', 'door_local_x': '0.000000000', 'threshold_x': '3463.650897522', 'threshold_z': '2014.149672241', 'outward_x': '0.231917680', 'outward_z': '0.972735416'}
PROFILE=["Cabinet d'herbier pour concepteurs de voiles", "Cabinet d'herbier pour concepteurs de voiles", 'occupants partagent herbier et formes', "cabinet_d'herbier_pour_concepteurs_de_voiles", 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:herbariumopen:weavepanel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
