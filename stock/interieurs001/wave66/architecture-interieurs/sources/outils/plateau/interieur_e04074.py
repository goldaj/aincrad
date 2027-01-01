"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04074'
SCENE='E04074'
ROW={'origin': 'E04074', 'entrance_id': '104074', 'model': 'Cite8', 'sx': '1.351111115', 'sy': '0.930379510', 'sz': '1.028448294', 'shell_width': '22.482488953', 'shell_depth': '10.531310530', 'ground_storey_height': '3.562423144', 'upper_storey_height': '2.893480276', 'storeys': '2', 'door_width': '3.053511120', 'door_height': '2.551100616', 'door_local_x': '0.000000000', 'threshold_x': '1417.915063324', 'threshold_z': '2167.669453430', 'outward_x': '-0.439625659', 'outward_z': '0.898181095'}
PROFILE=['Foyer des herboristes de réserves de feuilles', 'Foyer des herboristes de réserves de feuilles', 'occupants partagent herbier et formes', 'foyer_des_herboristes_de_réserves_de_feuilles', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:herbbox:rake']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
