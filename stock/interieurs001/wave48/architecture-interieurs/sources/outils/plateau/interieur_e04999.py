"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04999'
SCENE='E04999'
ROW={'origin': 'E04999', 'entrance_id': '104999', 'model': 'Cite3', 'sx': '0.704444439', 'sy': '1.035276890', 'sz': '0.874137951', 'shell_width': '11.721955470', 'shell_depth': '8.951172623', 'ground_storey_height': '3.717679311', 'upper_storey_height': '3.219711127', 'storeys': '3', 'door_width': '1.592044433', 'door_height': '2.838729232', 'door_local_x': '0.000000000', 'threshold_x': '3145.755007935', 'threshold_z': '2320.458618774', 'outward_x': '-0.300539344', 'outward_z': '0.953769418'}
PROFILE=['Atelier des cadres de relief textile', 'Atelier des cadres de relief textile', 'occupants partagent formes et graphique', 'atelier_des_cadres_de_relief_textile', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:moulding:weavepanel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
