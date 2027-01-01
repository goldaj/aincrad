"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02589'
SCENE='E02589'
ROW={'origin': 'E02589', 'entrance_id': '102589', 'model': 'Cite8', 'sx': '1.435555555', 'sy': '1.066017151', 'sz': '1.048275862', 'shell_width': '23.887644437', 'shell_depth': '10.734344832', 'ground_storey_height': '4.081779671', 'upper_storey_height': '3.315313339', 'storeys': '2', 'door_width': '3.244355555', 'door_height': '2.923019028', 'door_local_x': '0.000000000', 'threshold_x': '3736.714756165', 'threshold_z': '1859.107638550', 'outward_x': '0.431298587', 'outward_z': '-0.902209249'}
PROFILE=['Maison des transporteurs de denrées', 'Maison des transporteurs de denrées', 'occupants partagent carte et formes', 'maison_des_transporteurs_de_denrées', 'carte', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:scale:routeboard']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
