"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03687'
SCENE='E03687'
ROW={'origin': 'E03687', 'entrance_id': '103687', 'model': 'Cite1', 'sx': '1.417222256', 'sy': '0.981906831', 'sz': '1.159482783', 'shell_width': '23.582578345', 'shell_depth': '11.873103699', 'ground_storey_height': '3.669385828', 'upper_storey_height': '3.053730245', 'storeys': '3', 'door_width': '3.202922299', 'door_height': '2.692388531', 'door_local_x': '0.000000000', 'threshold_x': '3821.125025940', 'threshold_z': '2082.644041138', 'outward_x': '0.314158145', 'outward_z': '-0.949370665'}
PROFILE=['Foyer des copistes de mesures', 'Foyer des copistes de mesures', 'occupants partagent lettres et formes', 'foyer_des_copistes_de_mesures', 'lettres', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:measure:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
