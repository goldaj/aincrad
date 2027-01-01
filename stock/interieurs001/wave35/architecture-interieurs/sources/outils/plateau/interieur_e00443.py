"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00443'
SCENE='E00443'
ROW={'origin': 'E00443', 'entrance_id': '100443', 'model': 'Cite10', 'sx': '1.219444433', 'sy': '1.041760921', 'sz': '0.867241366', 'shell_width': '20.291555360', 'shell_depth': '8.880551592', 'ground_storey_height': '4.199338274', 'upper_storey_height': '3.239876466', 'storeys': '2', 'door_width': '2.755944418', 'door_height': '2.856508447', 'door_local_x': '0.000000000', 'threshold_x': '1830.262550964', 'threshold_z': '1379.990673218', 'outward_x': '0.606404818', 'outward_z': '0.795156084'}
PROFILE=['Salle des peignes et rubans', 'Salle des peignes et rubans', 'occupants partagent textile et formes', 'salle_des_peignes_et_rubans', 'textile', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:comb:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
