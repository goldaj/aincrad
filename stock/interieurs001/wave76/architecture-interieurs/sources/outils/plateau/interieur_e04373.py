"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04373'
SCENE='E04373'
ROW={'origin': 'E04373', 'entrance_id': '104373', 'model': 'Cite9', 'sx': '1.438888880', 'sy': '1.014400482', 'sz': '1.104310308', 'shell_width': '23.943110959', 'shell_depth': '11.308137551', 'ground_storey_height': '3.790814602', 'upper_storey_height': '3.154785500', 'storeys': '3', 'door_width': '3.251888868', 'door_height': '2.781486122', 'door_local_x': '0.000000000', 'threshold_x': '1871.785209351', 'threshold_z': '2218.797524414', 'outward_x': '0.303367908', 'outward_z': '0.952873503'}
PROFILE=['Atelier des écritoires pour pièces de tissage', 'Atelier des écritoires pour pièces de tissage', 'occupants partagent lettres et formes', 'atelier_des_écritoires_pour_pièces_de_tissage', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:writingcase:weavepanel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
