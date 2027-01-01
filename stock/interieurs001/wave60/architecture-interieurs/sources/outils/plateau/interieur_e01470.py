"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01470'
SCENE='E01470'
ROW={'origin': 'E01470', 'entrance_id': '101470', 'model': 'Cite7', 'sx': '1.137777739', 'sy': '1.050015569', 'sz': '0.962931032', 'shell_width': '18.932621577', 'shell_depth': '9.860413765', 'ground_storey_height': '3.770605907', 'upper_storey_height': '3.265548419', 'storeys': '3', 'door_width': '2.571377690', 'door_height': '2.879142689', 'door_local_x': '0.000000000', 'threshold_x': '4367.257135468', 'threshold_z': '1652.178692017', 'outward_x': '-0.365689168', 'outward_z': '0.930737037'}
PROFILE=['Maison des copistes de récits de métiers de cour', 'Maison des copistes de récits de métiers de cour', 'occupants partagent lettres et formes', 'maison_des_copistes_de_récits_de_métiers_de_cour', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:writingcase:loom']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
