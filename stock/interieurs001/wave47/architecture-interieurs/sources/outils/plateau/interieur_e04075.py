"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04075'
SCENE='E04075'
ROW={'origin': 'E04075', 'entrance_id': '104075', 'model': 'Cite11', 'sx': '1.344444448', 'sy': '1.033024311', 'sz': '1.057758666', 'shell_width': '22.371555607', 'shell_depth': '10.831448744', 'ground_storey_height': '3.709590301', 'upper_storey_height': '3.212705607', 'storeys': '3', 'door_width': '3.038444451', 'door_height': '2.832552661', 'door_local_x': '0.000000000', 'threshold_x': '3755.000352020', 'threshold_z': '2168.302035522', 'outward_x': '-0.313826744', 'outward_z': '0.949480265'}
PROFILE=['Atelier des graines de jardin', 'Atelier des graines de jardin', 'occupants partagent herbier et lettres', 'atelier_des_graines_de_jardin', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:seedbox:bookrest']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
