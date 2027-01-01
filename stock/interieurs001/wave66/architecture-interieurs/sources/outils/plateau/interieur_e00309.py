"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00309'
SCENE='E00309'
ROW={'origin': 'E00309', 'entrance_id': '100309', 'model': 'Cite4', 'sx': '0.745555554', 'sy': '1.038119078', 'sz': '0.938793131', 'shell_width': '12.406044416', 'shell_depth': '9.613241663', 'ground_storey_height': '3.974957948', 'upper_storey_height': '3.228550332', 'storeys': '2', 'door_width': '1.684955552', 'door_height': '2.846522511', 'door_local_x': '0.000000000', 'threshold_x': '2531.068746033', 'threshold_z': '1327.782162781', 'outward_x': '0.582264887', 'outward_z': '-0.812999140'}
PROFILE=['Bureau des inventaires de clochettes', 'Bureau des inventaires de clochettes', 'occupants partagent lettres et formes', 'bureau_des_inventaires_de_clochettes', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bell:scale']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
