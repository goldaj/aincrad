"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00957'
SCENE='E00957'
ROW={'origin': 'E00957', 'entrance_id': '100957', 'model': 'Cite9', 'sx': '0.967777799', 'sy': '1.073514462', 'sz': '1.006896555', 'shell_width': '16.103822573', 'shell_depth': '10.310620724', 'ground_storey_height': '4.011723543', 'upper_storey_height': '3.338629975', 'storeys': '3', 'door_width': '2.187177825', 'door_height': '2.943576653', 'door_local_x': '0.000000000', 'threshold_x': '2126.624885941', 'threshold_z': '1528.328471680', 'outward_x': '0.119270449', 'outward_z': '0.992861803'}
PROFILE=['Foyer des repas pour fabricants de tapis', 'Foyer des repas pour fabricants de tapis', 'occupants partagent effets et formes', 'foyer_des_repas_pour_fabricants_de_tapis', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:breadboard:weavepanel']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
