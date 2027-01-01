"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04925'
SCENE='E04925'
ROW={'origin': 'E04925', 'entrance_id': '104925', 'model': 'Cite8', 'sx': '1.072222178', 'sy': '1.096737146', 'sz': '1.203448288', 'shell_width': '17.841777043', 'shell_depth': '12.323310470', 'ground_storey_height': '4.199406533', 'upper_storey_height': '3.410852525', 'storeys': '2', 'door_width': '2.423222122', 'door_height': '3.007253255', 'door_local_x': '0.000000000', 'threshold_x': '867.862695999', 'threshold_z': '2309.745723267', 'outward_x': '0.175710380', 'outward_z': '0.984441904'}
PROFILE=['Foyer des jardiniers de jardins de musique de marché', 'Foyer des jardiniers de jardins de musique de marché', 'occupants partagent herbier et formes', 'foyer_des_jardiniers_de_jardins_de_musique_de_marché', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:rake:bell']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
