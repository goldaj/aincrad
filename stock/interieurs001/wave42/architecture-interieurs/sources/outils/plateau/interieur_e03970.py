"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03970'
SCENE='E03970'
ROW={'origin': 'E03970', 'entrance_id': '103970', 'model': 'Cite7', 'sx': '1.178333338', 'sy': '1.066606760', 'sz': '0.837931058', 'shell_width': '19.607466739', 'shell_depth': '8.580414033', 'ground_storey_height': '3.830184875', 'upper_storey_height': '3.317147024', 'storeys': '3', 'door_width': '2.663033343', 'door_height': '2.924635736', 'door_local_x': '0.000000000', 'threshold_x': '2073.479657135', 'threshold_z': '2147.241691895', 'outward_x': '0.445104099', 'outward_z': '0.895478833'}
PROFILE=['Atelier des peignes de coiffure', 'Atelier des peignes de coiffure', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_coiffure', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:comb:beadtray']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
