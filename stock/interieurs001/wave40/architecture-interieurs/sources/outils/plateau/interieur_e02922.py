"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02922'
SCENE='E02922'
ROW={'origin': 'E02922', 'entrance_id': '102922', 'model': 'Cite10', 'sx': '0.739444456', 'sy': '1.035851598', 'sz': '1.243103421', 'shell_width': '12.304355753', 'shell_depth': '12.729379034', 'ground_storey_height': '4.175517791', 'upper_storey_height': '3.221498469', 'storeys': '2', 'door_width': '1.671144471', 'door_height': '2.840305081', 'door_local_x': '0.000000000', 'threshold_x': '3560.301838989', 'threshold_z': '1920.126227417', 'outward_x': '-0.137963157', 'outward_z': '-0.990437362'}
PROFILE=['Atelier des peignes fins de bois', 'Atelier des peignes fins de bois', 'occupants partagent formes et graphique', 'atelier_des_peignes_fins_de_bois', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:comb:beadtray']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
