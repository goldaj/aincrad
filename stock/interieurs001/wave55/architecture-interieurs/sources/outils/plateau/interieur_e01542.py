"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01542'
SCENE='E01542'
ROW={'origin': 'E01542', 'entrance_id': '101542', 'model': 'Cite8', 'sx': '1.421111156', 'sy': '0.990766406', 'sz': '0.973275867', 'shell_width': '23.647289643', 'shell_depth': '9.966344883', 'ground_storey_height': '3.793644569', 'upper_storey_height': '3.081283523', 'storeys': '2', 'door_width': '3.211711214', 'door_height': '2.716681485', 'door_local_x': '0.000000000', 'threshold_x': '3916.829735718', 'threshold_z': '1658.856828613', 'outward_x': '0.614009716', 'outward_z': '-0.789298466'}
PROFILE=['Foyer des semis de plantes à fleurs', 'Foyer des semis de plantes à fleurs', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_fleurs', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
