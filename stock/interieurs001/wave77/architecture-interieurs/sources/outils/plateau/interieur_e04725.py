"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04725'
SCENE='E04725'
ROW={'origin': 'E04725', 'entrance_id': '104725', 'model': 'Cite9', 'sx': '1.002777767', 'sy': '1.039088607', 'sz': '0.840517260', 'shell_width': '16.686222039', 'shell_depth': '8.606896740', 'ground_storey_height': '3.883074124', 'upper_storey_height': '3.231565567', 'storeys': '3', 'door_width': '2.266277753', 'door_height': '2.849180960', 'door_local_x': '0.000000000', 'threshold_x': '2482.636599731', 'threshold_z': '2273.260071106', 'outward_x': '-0.630540359', 'outward_z': '0.776156463'}
PROFILE=['Maison des chandeliers des coffrets de voyage', 'Maison des chandeliers des coffrets de voyage', 'occupants partagent effets et formes', 'maison_des_chandeliers_des_coffrets_de_voyage', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:candlestand:memorybox']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
