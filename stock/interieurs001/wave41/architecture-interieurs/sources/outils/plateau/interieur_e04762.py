"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04762'
SCENE='E04762'
ROW={'origin': 'E04762', 'entrance_id': '104762', 'model': 'Cite0', 'sx': '1.106666686', 'sy': '1.079441309', 'sz': '1.076724133', 'shell_width': '18.414933656', 'shell_depth': '11.025655121', 'ground_storey_height': '4.133180772', 'upper_storey_height': '3.357062471', 'storeys': '2', 'door_width': '2.501066710', 'door_height': '2.959828069', 'door_local_x': '0.000000000', 'threshold_x': '655.917615967', 'threshold_z': '2281.800646973', 'outward_x': '-0.553682257', 'outward_z': '0.832728022'}
PROFILE=['Maison des réparateurs de navettes', 'Maison des réparateurs de navettes', 'occupants partagent formes et lettres', 'maison_des_réparateurs_de_navettes', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:shuttle:measure']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
