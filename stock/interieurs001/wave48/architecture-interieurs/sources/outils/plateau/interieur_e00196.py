"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00196'
SCENE='E00196'
ROW={'origin': 'E00196', 'entrance_id': '100196', 'model': 'Cite0', 'sx': '1.286111151', 'sy': '1.096713901', 'sz': '1.118965569', 'shell_width': '21.400889559', 'shell_depth': '11.458207426', 'ground_storey_height': '4.199317525', 'upper_storey_height': '3.410780231', 'storeys': '2', 'door_width': '2.906611202', 'door_height': '3.007189515', 'door_local_x': '0.000000000', 'threshold_x': '2682.453802185', 'threshold_z': '1285.345238037', 'outward_x': '0.377679163', 'outward_z': '-0.925936526'}
PROFILE=['Foyer des copistes de guilde', 'Foyer des copistes de guilde', 'occupants partagent lettres et formes', 'foyer_des_copistes_de_guilde', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:ledgeropen:bottle']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
