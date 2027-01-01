"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03737'
SCENE='E03737'
ROW={'origin': 'E03737', 'entrance_id': '103737', 'model': 'Cite6', 'sx': '1.047777780', 'sy': '0.965319157', 'sz': '0.897413783', 'shell_width': '17.435022261', 'shell_depth': '9.189517135', 'ground_storey_height': '3.891201520', 'upper_storey_height': '3.002142577', 'storeys': '2', 'door_width': '2.367977783', 'door_height': '2.646905128', 'door_local_x': '0.000000000', 'threshold_x': '1914.131181183', 'threshold_z': '2095.457793274', 'outward_x': '-0.458959724', 'outward_z': '-0.888457074'}
PROFILE=['Maison des peignes de famille', 'Maison des peignes de famille', 'occupants partagent formes et souvenirs', 'maison_des_peignes_de_famille', 'formes', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:comb:memorybox']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
