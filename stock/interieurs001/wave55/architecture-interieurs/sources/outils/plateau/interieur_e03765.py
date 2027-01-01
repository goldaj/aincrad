"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03765'
SCENE='E03765'
ROW={'origin': 'E03765', 'entrance_id': '103765', 'model': 'Cite10', 'sx': '0.767777802', 'sy': '0.967803121', 'sz': '0.906896550', 'shell_width': '12.775822632', 'shell_depth': '9.286620673', 'ground_storey_height': '3.901214379', 'upper_storey_height': '3.009867705', 'storeys': '2', 'door_width': '1.735177833', 'door_height': '2.653716157', 'door_local_x': '0.000000000', 'threshold_x': '3433.965140228', 'threshold_z': '2100.188518677', 'outward_x': '0.337095244', 'outward_z': '-0.941470550'}
PROFILE=['Foyer des herboristes de printemps', 'Foyer des herboristes de printemps', 'occupants partagent herbier et formes', 'foyer_des_herboristes_de_printemps', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:herbbox:rake']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
