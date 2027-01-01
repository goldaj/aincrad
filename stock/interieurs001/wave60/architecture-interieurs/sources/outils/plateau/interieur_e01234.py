"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01234'
SCENE='E01234'
ROW={'origin': 'E01234', 'entrance_id': '101234', 'model': 'Cite3', 'sx': '0.874999996', 'sy': '1.137568712', 'sz': '1.037068965', 'shell_width': '14.559999932', 'shell_depth': '10.619586198', 'ground_storey_height': '4.085009246', 'upper_storey_height': '3.537838695', 'storeys': '3', 'door_width': '1.977499991', 'door_height': '3.119213409', 'door_local_x': '0.000000000', 'threshold_x': '1368.614318237', 'threshold_z': '1596.117812805', 'outward_x': '-0.679057056', 'outward_z': '0.734085495'}
PROFILE=['Foyer des semis de plantes à fleurs rouges', 'Foyer des semis de plantes à fleurs rouges', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_fleurs_rouges', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
