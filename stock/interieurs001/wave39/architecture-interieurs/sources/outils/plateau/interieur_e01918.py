"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01918'
SCENE='E01918'
ROW={'origin': 'E01918', 'entrance_id': '101918', 'model': 'Cite2', 'sx': '1.067222229', 'sy': '1.041585922', 'sz': '0.843965518', 'shell_width': '17.758577898', 'shell_depth': '8.642206908', 'ground_storey_height': '4.198632853', 'upper_storey_height': '3.239332218', 'storeys': '2', 'door_width': '2.411922239', 'door_height': '2.856028599', 'door_local_x': '0.000000000', 'threshold_x': '3764.645030670', 'threshold_z': '1733.941621094', 'outward_x': '0.454767879', 'outward_z': '-0.890610002'}
PROFILE=['Maison des passeurs de lecture', 'Maison des passeurs de lecture', 'occupants partagent lettres et carte', 'maison_des_passeurs_de_lecture', 'lettres', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:bookrest:routeboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
