"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03285'
SCENE='E03285'
ROW={'origin': 'E03285', 'entrance_id': '103285', 'model': 'Cite10', 'sx': '1.203333322', 'sy': '1.041827202', 'sz': '0.920689657', 'shell_width': '20.023466483', 'shell_depth': '9.427862085', 'ground_storey_height': '4.199605451', 'upper_storey_height': '3.240082598', 'storeys': '2', 'door_width': '2.719533308', 'door_height': '2.856690187', 'door_local_x': '0.000000000', 'threshold_x': '1124.033124161', 'threshold_z': '1992.365157166', 'outward_x': '0.089763475', 'outward_z': '-0.995963111'}
PROFILE=['Atelier des peignes de métier', 'Atelier des peignes de métier', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_métier', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:comb:loom']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
