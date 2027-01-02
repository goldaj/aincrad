"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03575'
SCENE='E03575'
ROW={'origin': 'E03575', 'entrance_id': '103575', 'model': 'Cite9', 'sx': '0.719444422', 'sy': '1.073105574', 'sz': '1.031896541', 'shell_width': '11.971555178', 'shell_depth': '10.566620576', 'ground_storey_height': '4.010195529', 'upper_storey_height': '3.337358334', 'storeys': '3', 'door_width': '1.625944393', 'door_height': '2.942455483', 'door_local_x': '0.000000000', 'threshold_x': '1397.449717560', 'threshold_z': '2055.194724121', 'outward_x': '0.352005045', 'outward_z': '-0.935998103'}
PROFILE=["Cabinet d'herbier pour concepteurs de tapis", "Cabinet d'herbier pour concepteurs de tapis", 'occupants partagent herbier et formes', "cabinet_d'herbier_pour_concepteurs_de_tapis", 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:herbariumopen:weavepanel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
