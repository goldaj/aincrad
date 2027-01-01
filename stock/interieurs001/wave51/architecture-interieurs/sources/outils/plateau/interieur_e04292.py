"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04292'
SCENE='E04292'
ROW={'origin': 'E04292', 'entrance_id': '104292', 'model': 'Cite4', 'sx': '1.106666703', 'sy': '1.007822156', 'sz': '0.846551714', 'shell_width': '18.414933940', 'shell_depth': '8.668689549', 'ground_storey_height': '3.858951035', 'upper_storey_height': '3.134326905', 'storeys': '2', 'door_width': '2.501066749', 'door_height': '2.763448352', 'door_local_x': '0.000000000', 'threshold_x': '1681.599777679', 'threshold_z': '2196.401333313', 'outward_x': '-0.311505793', 'outward_z': '-0.950244253'}
PROFILE=['Foyer des jardiniers de passage', 'Foyer des jardiniers de passage', 'occupants partagent herbier et carte', 'foyer_des_jardiniers_de_passage', 'herbier', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:seedbox:routeboard']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
