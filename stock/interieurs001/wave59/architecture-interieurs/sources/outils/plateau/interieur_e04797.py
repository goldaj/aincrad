"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04797'
SCENE='E04797'
ROW={'origin': 'E04797', 'entrance_id': '104797', 'model': 'Cite8', 'sx': '1.082222208', 'sy': '1.021882772', 'sz': '1.214655204', 'shell_width': '18.008177549', 'shell_depth': '12.438069287', 'ground_storey_height': '3.912789136', 'upper_storey_height': '3.178055422', 'storeys': '2', 'door_width': '2.445822191', 'door_height': '2.802002562', 'door_local_x': '0.000000000', 'threshold_x': '3265.056040649', 'threshold_z': '2275.538339844', 'outward_x': '0.267911046', 'outward_z': '-0.963443652'}
PROFILE=['Foyer des jardiniers de jardins de lecture', 'Foyer des jardiniers de jardins de lecture', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_jardins_de_lecture', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:rake:ledgeropen']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
