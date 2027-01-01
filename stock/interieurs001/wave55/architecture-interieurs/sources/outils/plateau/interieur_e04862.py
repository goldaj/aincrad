"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04862'
SCENE='E04862'
ROW={'origin': 'E04862', 'entrance_id': '104862', 'model': 'Cite9', 'sx': '1.428888841', 'sy': '1.114073515', 'sz': '1.254310305', 'shell_width': '23.776710320', 'shell_depth': '12.844137520', 'ground_storey_height': '4.163292725', 'upper_storey_height': '3.464768631', 'storeys': '3', 'door_width': '3.229288781', 'door_height': '3.054789578', 'door_local_x': '0.000000000', 'threshold_x': '4826.080642700', 'threshold_z': '2298.719739380', 'outward_x': '0.442288689', 'outward_z': '0.896872742'}
PROFILE=['Foyer des jardiniers de pergolas', 'Foyer des jardiniers de pergolas', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_pergolas', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:rake:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
