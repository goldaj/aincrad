"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00262'
SCENE='E00262'
ROW={'origin': 'E00262', 'entrance_id': '100262', 'model': 'Cite10', 'sx': '0.959444438', 'sy': '1.001244187', 'sz': '1.048275871', 'shell_width': '15.965155447', 'shell_depth': '10.734344921', 'ground_storey_height': '4.036015319', 'upper_storey_height': '3.113869423', 'storeys': '2', 'door_width': '2.168344430', 'door_height': '2.745411562', 'door_local_x': '0.000000000', 'threshold_x': '2140.906493835', 'threshold_z': '1320.721609497', 'outward_x': '-0.555860441', 'outward_z': '0.831275628'}
PROFILE=['Atelier des carnets de menuiserie', 'Atelier des carnets de menuiserie', 'occupants partagent volumes et formes', 'atelier_des_carnets_de_menuiserie', 'volumes', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:ledgeropen:moulding']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
