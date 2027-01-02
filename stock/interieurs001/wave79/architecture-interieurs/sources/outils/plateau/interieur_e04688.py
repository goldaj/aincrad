"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04688'
SCENE='E04688'
ROW={'origin': 'E04688', 'entrance_id': '104688', 'model': 'Cite3', 'sx': '1.107777778', 'sy': '0.971095204', 'sz': '1.102586210', 'shell_width': '18.433422227', 'shell_depth': '11.290482787', 'ground_storey_height': '3.487202879', 'upper_storey_height': '3.020106086', 'storeys': '3', 'door_width': '2.503577778', 'door_height': '2.662743050', 'door_local_x': '0.000000000', 'threshold_x': '2152.293961487', 'threshold_z': '2269.151385803', 'outward_x': '-0.589196361', 'outward_z': '0.807989881'}
PROFILE=['Foyer des repas et coffrets à souvenirs', 'Foyer des repas et coffrets à souvenirs', 'occupants partagent effets et lettres', 'foyer_des_repas_et_coffrets_à_souvenirs', 'effets', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:breadboard:memorybox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
