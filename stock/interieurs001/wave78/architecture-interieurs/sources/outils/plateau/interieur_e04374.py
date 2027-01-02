"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04374'
SCENE='E04374'
ROW={'origin': 'E04374', 'entrance_id': '104374', 'model': 'Cite1', 'sx': '1.346666695', 'sy': '1.075309038', 'sz': '1.174999996', 'shell_width': '22.408533799', 'shell_depth': '12.031999962', 'ground_storey_height': '4.018429876', 'upper_storey_height': '3.344211109', 'storeys': '3', 'door_width': '3.043466730', 'door_height': '2.948497383', 'door_local_x': '0.000000000', 'threshold_x': '2378.365143738', 'threshold_z': '2218.283364258', 'outward_x': '-0.590887314', 'outward_z': '0.806754103'}
PROFILE=["Bureau des pesées de cadres d'ornement", "Bureau des pesées de cadres d'ornement", 'occupants partagent formes et graphique', "bureau_des_pesées_de_cadres_d'ornement", 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:scale:moulding']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
