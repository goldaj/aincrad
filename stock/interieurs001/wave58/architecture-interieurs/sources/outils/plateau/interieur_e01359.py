"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01359'
SCENE='E01359'
ROW={'origin': 'E01359', 'entrance_id': '101359', 'model': 'Cite4', 'sx': '1.091666689', 'sy': '1.043340087', 'sz': '0.847413767', 'shell_width': '18.165333703', 'shell_depth': '8.677516979', 'ground_storey_height': '3.994949193', 'upper_storey_height': '3.244787670', 'storeys': '2', 'door_width': '2.467166717', 'door_height': '2.860838518', 'door_local_x': '0.000000000', 'threshold_x': '2026.066183014', 'threshold_z': '1618.913323364', 'outward_x': '0.545370695', 'outward_z': '-0.838194968'}
PROFILE=['Foyer des semis de plantes à graines', 'Foyer des semis de plantes à graines', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_graines', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
