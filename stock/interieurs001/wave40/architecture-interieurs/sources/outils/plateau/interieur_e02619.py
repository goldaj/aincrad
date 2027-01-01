"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02619'
SCENE='E02619'
ROW={'origin': 'E02619', 'entrance_id': '102619', 'model': 'Cite1', 'sx': '0.813888905', 'sy': '0.978738010', 'sz': '0.862931037', 'shell_width': '13.543111382', 'shell_depth': '8.836413820', 'ground_storey_height': '3.657543943', 'upper_storey_height': '3.043875211', 'storeys': '3', 'door_width': '1.839388926', 'door_height': '2.683699623', 'door_local_x': '0.000000000', 'threshold_x': '1866.652673340', 'threshold_z': '1873.483872070', 'outward_x': '0.484962238', 'outward_z': '0.874535092'}
PROFILE=['Maison des gardes de jardins', 'Maison des gardes de jardins', 'occupants partagent herbier et carte', 'maison_des_gardes_de_jardins', 'herbier', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:rake:routeboard']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
