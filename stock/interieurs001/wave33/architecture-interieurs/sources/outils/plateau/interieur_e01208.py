"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01208'
SCENE='E01208'
ROW={'origin': 'E01208', 'entrance_id': '101208', 'model': 'Cite1', 'sx': '0.697777802', 'sy': '1.071357846', 'sz': '0.834482779', 'shell_width': '11.611022628', 'shell_depth': '8.545103655', 'ground_storey_height': '4.003664271', 'upper_storey_height': '3.331922902', 'storeys': '3', 'door_width': '1.576977833', 'door_height': '2.937663214', 'door_local_x': '0.000000000', 'threshold_x': '2731.902561417', 'threshold_z': '1582.031669922', 'outward_x': '-0.266229117', 'outward_z': '-0.963909776'}
PROFILE=['Salle des jeux aux toupies', 'Salle des jeux aux toupies', 'occupants partagent jetons et formes', 'salle_des_jeux_aux_toupies', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:gameboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
