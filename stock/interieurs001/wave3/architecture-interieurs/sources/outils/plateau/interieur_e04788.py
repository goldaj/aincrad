"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e04788'
SCENE='E04788'
ROW={'origin': 'E04788', 'entrance_id': '104788', 'model': 'Cite6', 'sx': '1.202777754', 'sy': '0.957569063', 'sz': '1.137931010', 'shell_width': '20.014221828', 'shell_depth': '11.652413542', 'ground_storey_height': '3.859960892', 'upper_storey_height': '2.978039785', 'storeys': '2', 'door_width': '2.718277724', 'door_height': '2.625654370', 'door_local_x': '0.000000000', 'threshold_x': '4844.377437134', 'threshold_z': '2275.189184570', 'outward_x': '-0.467312725', 'outward_z': '-0.884092086'}
PROFILE=['Foyer des amis du petit théâtre', 'Petit théâtre', "groupe d'amis qui compose de petites scènes", 'theatre_triptyque', 'masques', 'banquettes', 'textile', '664443', 'b98f70', '795a82', 'e1d1b8', '5b716c', 'theatre']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
