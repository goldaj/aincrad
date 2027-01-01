"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04939'
SCENE='E04939'
ROW={'origin': 'E04939', 'entrance_id': '104939', 'model': 'Cite9', 'sx': '1.328333391', 'sy': '1.045812368', 'sz': '1.258620658', 'shell_width': '22.103467626', 'shell_depth': '12.888275534', 'ground_storey_height': '3.908200821', 'upper_storey_height': '3.252476466', 'storeys': '3', 'door_width': '3.002033464', 'door_height': '2.867617514', 'door_local_x': '0.000000000', 'threshold_x': '3664.517361145', 'threshold_z': '2312.290653076', 'outward_x': '0.513241694', 'outward_z': '0.858244117'}
PROFILE=['Foyer des jardiniers de jardins de halte', 'Foyer des jardiniers de jardins de halte', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_jardins_de_halte', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:rake:ledgeropen']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
