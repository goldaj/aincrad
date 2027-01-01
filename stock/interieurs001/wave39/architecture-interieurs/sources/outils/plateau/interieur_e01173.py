"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01173'
SCENE='E01173'
ROW={'origin': 'E01173', 'entrance_id': '101173', 'model': 'Cite2', 'sx': '1.071666683', 'sy': '0.974749088', 'sz': '0.925862046', 'shell_width': '17.832533602', 'shell_depth': '9.480827355', 'ground_storey_height': '3.929213575', 'upper_storey_height': '3.031469665', 'storeys': '2', 'door_width': '2.421966703', 'door_height': '2.672762000', 'door_local_x': '0.000000000', 'threshold_x': '3454.619274292', 'threshold_z': '1581.153719482', 'outward_x': '-0.514888459', 'outward_z': '0.857257181'}
PROFILE=['Bureau des échanges de tissus', 'Bureau des échanges de tissus', 'occupants partagent lettres et formes', 'bureau_des_échanges_de_tissus', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:ledgeropen:weavepanel']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
