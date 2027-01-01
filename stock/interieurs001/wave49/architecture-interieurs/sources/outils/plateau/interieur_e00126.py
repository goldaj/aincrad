"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00126'
SCENE='E00126'
ROW={'origin': 'E00126', 'entrance_id': '100126', 'model': 'Cite7', 'sx': '1.129444464', 'sy': '1.061996698', 'sz': '1.162068992', 'shell_width': '18.793955881', 'shell_depth': '11.899586480', 'ground_storey_height': '3.813630144', 'upper_storey_height': '3.302809732', 'storeys': '3', 'door_width': '2.552544489', 'door_height': '2.911994947', 'door_local_x': '0.000000000', 'threshold_x': '2425.729569397', 'threshold_z': '1255.126558533', 'outward_x': '0.541121265', 'outward_z': '-0.840944574'}
PROFILE=['Bureau des locations de salles', 'Bureau des locations de salles', 'occupants partagent lettres et formes', 'bureau_des_locations_de_salles', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:ledgeropen:modelarch']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
