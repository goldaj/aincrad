"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03658'
SCENE='E03658'
ROW={'origin': 'E03658', 'entrance_id': '103658', 'model': 'Cite7', 'sx': '0.825555558', 'sy': '1.154910564', 'sz': '0.981896577', 'shell_width': '13.737244491', 'shell_depth': '10.054620948', 'ground_storey_height': '4.147283837', 'upper_storey_height': '3.591771855', 'storeys': '3', 'door_width': '1.865755562', 'door_height': '3.166764768', 'door_local_x': '0.000000000', 'threshold_x': '4401.463059235', 'threshold_z': '2077.355897522', 'outward_x': '0.330843802', 'outward_z': '-0.943685529'}
PROFILE=['Foyer des échanges de semences', 'Foyer des échanges de semences', 'occupants partagent herbier et lettres', 'foyer_des_échanges_de_semences', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:seedbox:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
