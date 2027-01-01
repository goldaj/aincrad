"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00746'
SCENE='E00746'
ROW={'origin': 'E00746', 'entrance_id': '100746', 'model': 'Cite6', 'sx': '0.965555534', 'sy': '1.004358053', 'sz': '1.046551725', 'shell_width': '16.066844092', 'shell_depth': '10.716689666', 'ground_storey_height': '4.048567312', 'upper_storey_height': '3.123553545', 'storeys': '2', 'door_width': '2.182155508', 'door_height': '2.753949782', 'door_local_x': '0.000000000', 'threshold_x': '3937.525953064', 'threshold_z': '1471.808290710', 'outward_x': '-0.510242743', 'outward_z': '0.860030431'}
PROFILE=['Maison des guetteurs de faubourg', 'Maison des guetteurs de faubourg', 'occupants partagent carte et formes', 'maison_des_guetteurs_de_faubourg', 'carte', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bell:routeboard']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
