"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01096'
SCENE='E01096'
ROW={'origin': 'E01096', 'entrance_id': '101096', 'model': 'Cite9', 'sx': '0.691666645', 'sy': '1.039939880', 'sz': '0.911206912', 'shell_width': '11.509332977', 'shell_depth': '9.330758776', 'ground_storey_height': '3.886255333', 'upper_storey_height': '3.234213028', 'storeys': '3', 'door_width': '1.563166618', 'door_height': '2.851515152', 'door_local_x': '0.000000000', 'threshold_x': '2010.170686951', 'threshold_z': '1552.566711121', 'outward_x': '0.557455344', 'outward_z': '-0.830206925'}
PROFILE=['Maison des soins du bois', 'Maison des soins du bois', 'occupants partagent formes et souvenirs', 'maison_des_soins_du_bois', 'formes', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:duster:moulding']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
