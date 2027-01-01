"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00533'
SCENE='E00533'
ROW={'origin': 'E00533', 'entrance_id': '100533', 'model': 'Cite11', 'sx': '0.869444433', 'sy': '0.937100172', 'sz': '1.181896572', 'shell_width': '14.467555368', 'shell_depth': '12.102620897', 'ground_storey_height': '3.365126718', 'upper_storey_height': '2.914381535', 'storeys': '3', 'door_width': '1.964944419', 'door_height': '2.569528672', 'door_local_x': '0.000000000', 'threshold_x': '2281.219649658', 'threshold_z': '1408.275534363', 'outward_x': '-0.561939009', 'outward_z': '0.827178669'}
PROFILE=['Cercle des jardiniers de cour', 'Cercle des jardiniers de cour', 'occupants partagent herbier et formes', 'cercle_des_jardiniers_de_cour', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:rake:gardenlabel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
