"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00239'
SCENE='E00239'
ROW={'origin': 'E00239', 'entrance_id': '100239', 'model': 'Cite11', 'sx': '1.019999978', 'sy': '1.015240192', 'sz': '1.225862115', 'shell_width': '16.972799639', 'shell_depth': '12.552828053', 'ground_storey_height': '3.645727531', 'upper_storey_height': '3.157396998', 'storeys': '3', 'door_width': '2.305199951', 'door_height': '2.783788608', 'door_local_x': '0.000000000', 'threshold_x': '2609.006890259', 'threshold_z': '1313.498622437', 'outward_x': '-0.374930228', 'outward_z': '0.927053032'}
PROFILE=['Bureau des inventaires de pots de gravure', 'Bureau des inventaires de pots de gravure', 'occupants partagent lettres et formes', 'bureau_des_inventaires_de_pots_de_gravure', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bottle:pigmenttray']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
