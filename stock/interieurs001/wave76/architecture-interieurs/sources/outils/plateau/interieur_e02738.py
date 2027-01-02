"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02738'
SCENE='E02738'
ROW={'origin': 'E02738', 'entrance_id': '102738', 'model': 'Cite11', 'sx': '1.206111146', 'sy': '1.030691028', 'sz': '0.962931016', 'shell_width': '20.069689464', 'shell_depth': '9.860413604', 'ground_storey_height': '3.701211480', 'upper_storey_height': '3.205449096', 'storeys': '3', 'door_width': '2.725811189', 'door_height': '2.826154798', 'door_local_x': '0.000000000', 'threshold_x': '1109.850847988', 'threshold_z': '1895.997583313', 'outward_x': '-0.032282979', 'outward_z': '0.999478769'}
PROFILE=['Atelier des chandeliers à reliefs de tissu', 'Atelier des chandeliers à reliefs de tissu', 'occupants partagent formes et effets', 'atelier_des_chandeliers_à_reliefs_de_tissu', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:candlestand:weavepanel']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
