"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04790'
SCENE='E04790'
ROW={'origin': 'E04790', 'entrance_id': '104790', 'model': 'Cite11', 'sx': '1.226666704', 'sy': '1.095376253', 'sz': '0.988793083', 'shell_width': '20.411733952', 'shell_depth': '10.125241165', 'ground_storey_height': '3.933496125', 'upper_storey_height': '3.406620147', 'storeys': '3', 'door_width': '2.772266751', 'door_height': '3.003521686', 'door_local_x': '0.000000000', 'threshold_x': '2649.253544312', 'threshold_z': '2284.512236633', 'outward_x': '-0.627419593', 'outward_z': '0.778681356'}
PROFILE=['Maison des lettres et souvenirs', 'Maison des lettres et souvenirs', 'occupants partagent lettres et souvenirs', 'maison_des_lettres_et_souvenirs', 'lettres', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:writingcase:memorybox']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
