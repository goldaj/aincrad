"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04991'
SCENE='E04991'
ROW={'origin': 'E04991', 'entrance_id': '104991', 'model': 'Cite5', 'sx': '1.388888920', 'sy': '0.986648083', 'sz': '1.097413776', 'shell_width': '23.111111623', 'shell_depth': '11.237517064', 'ground_storey_height': '3.687103885', 'upper_storey_height': '3.068475537', 'storeys': '3', 'door_width': '3.138888958', 'door_height': '2.705389043', 'door_local_x': '0.000000000', 'threshold_x': '2659.850803528', 'threshold_z': '2319.486152954', 'outward_x': '-0.622787762', 'outward_z': '0.782390825'}
PROFILE=['Foyer des jardiniers de jardins de musique de printemps', 'Foyer des jardiniers de jardins de musique de printemps', 'occupants partagent herbier et formes', 'foyer_des_jardiniers_de_jardins_de_musique_de_printemps', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:rake:bell']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
