"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00707'
SCENE='E00707'
ROW={'origin': 'E00707', 'entrance_id': '100707', 'model': 'Cite4', 'sx': '1.041111121', 'sy': '1.060330987', 'sz': '0.926724137', 'shell_width': '17.324089046', 'shell_depth': '9.489655161', 'ground_storey_height': '4.060007349', 'upper_storey_height': '3.297629369', 'storeys': '2', 'door_width': '2.352911132', 'door_height': '2.907427566', 'door_local_x': '0.000000000', 'threshold_x': '3585.210753860', 'threshold_z': '1459.974254456', 'outward_x': '-0.130526194', 'outward_z': '0.991444861'}
PROFILE=['Atelier des mécanismes de toupie équilibrée', 'Atelier des mécanismes de toupie équilibrée', 'occupants partagent formes et jetons', 'atelier_des_mécanismes_de_toupie_équilibrée', 'formes', 'effets', 'jetons', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:scale']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
