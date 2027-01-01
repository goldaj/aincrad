"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00913'
SCENE='E00913'
ROW={'origin': 'E00913', 'entrance_id': '100913', 'model': 'Cite1', 'sx': '0.737222198', 'sy': '1.042671800', 'sz': '1.126724092', 'shell_width': '12.267377368', 'shell_depth': '11.537654697', 'ground_storey_height': '3.896464515', 'upper_storey_height': '3.242709297', 'storeys': '3', 'door_width': '1.666122167', 'door_height': '2.859006075', 'door_local_x': '0.000000000', 'threshold_x': '2233.388001862', 'threshold_z': '1517.037706909', 'outward_x': '0.119270451', 'outward_z': '0.992861803'}
PROFILE=['Foyer des fabricants de housses de livres de voyage', 'Foyer des fabricants de housses de livres de voyage', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_livres_de_voyage', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:sewingbox:measure']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
