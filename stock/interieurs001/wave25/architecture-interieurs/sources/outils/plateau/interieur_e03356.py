"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03356'
SCENE='E03356'
ROW={'origin': 'E03356', 'entrance_id': '103356', 'model': 'Cite1', 'sx': '1.182222218', 'sy': '1.001159668', 'sz': '1.131034447', 'shell_width': '19.672177707', 'shell_depth': '11.581792740', 'ground_storey_height': '3.741333679', 'upper_storey_height': '3.113606567', 'storeys': '3', 'door_width': '2.671822213', 'door_height': '2.745179810', 'door_local_x': '0.000000000', 'threshold_x': '1868.508392029', 'threshold_z': '2016.434622498', 'outward_x': '-0.606404807', 'outward_z': '0.795156091'}
PROFILE=['Atelier des cadres de souvenirs', 'Atelier des cadres de souvenirs', 'occupants partagent formes et souvenirs', 'cadres_de_souvenirs', 'formes', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:moulding:memorybox']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
