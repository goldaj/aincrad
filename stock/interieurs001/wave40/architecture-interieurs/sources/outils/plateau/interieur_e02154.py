"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02154'
SCENE='E02154'
ROW={'origin': 'E02154', 'entrance_id': '102154', 'model': 'Cite0', 'sx': '1.331666693', 'sy': '1.038125396', 'sz': '0.853448307', 'shell_width': '22.158933780', 'shell_depth': '8.739310666', 'ground_storey_height': '3.974982140', 'upper_storey_height': '3.228569981', 'storeys': '2', 'door_width': '3.009566727', 'door_height': '2.846539835', 'door_local_x': '0.000000000', 'threshold_x': '4070.719435425', 'threshold_z': '1787.192393188', 'outward_x': '-0.325073029', 'outward_z': '0.945688916'}
PROFILE=['Atelier des cases miniatures', 'Atelier des cases miniatures', 'occupants partagent formes et graphique', 'atelier_des_cases_miniatures', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:tilemodel:slate']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
