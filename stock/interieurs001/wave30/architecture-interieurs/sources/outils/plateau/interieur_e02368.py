"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02368'
SCENE='E02368'
ROW={'origin': 'E02368', 'entrance_id': '102368', 'model': 'Cite8', 'sx': '1.240555520', 'sy': '1.064021945', 'sz': '1.187068951', 'shell_width': '20.642843857', 'shell_depth': '12.155586063', 'ground_storey_height': '4.074140027', 'upper_storey_height': '3.309108249', 'storeys': '2', 'door_width': '2.803655476', 'door_height': '2.917548173', 'door_local_x': '0.000000000', 'threshold_x': '4409.609443359', 'threshold_z': '1829.185856323', 'outward_x': '-0.348899212', 'outward_z': '0.937160253'}
PROFILE=['Maison des souvenirs de promenade', 'Maison des souvenirs de promenade', 'occupants partagent souvenirs et carte', 'maison_des_souvenirs_de_promenade', 'souvenirs', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:memorybox:routeboard']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
