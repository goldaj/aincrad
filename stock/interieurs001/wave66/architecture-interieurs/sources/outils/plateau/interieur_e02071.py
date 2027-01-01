"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02071'
SCENE='E02071'
ROW={'origin': 'E02071', 'entrance_id': '102071', 'model': 'Cite8', 'sx': '1.251111099', 'sy': '0.953183234', 'sz': '1.106034449', 'shell_width': '20.818488689', 'shell_depth': '11.325792761', 'ground_storey_height': '3.649738602', 'upper_storey_height': '2.964399857', 'storeys': '2', 'door_width': '2.827511084', 'door_height': '2.613628427', 'door_local_x': '0.000000000', 'threshold_x': '3666.607454987', 'threshold_z': '1773.949532471', 'outward_x': '-0.383650699', 'outward_z': '0.923478284'}
PROFILE=['Maison des gardes de pots de cour', 'Maison des gardes de pots de cour', 'occupants partagent formes et herbier', 'maison_des_gardes_de_pots_de_cour', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:bottle:rake']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
