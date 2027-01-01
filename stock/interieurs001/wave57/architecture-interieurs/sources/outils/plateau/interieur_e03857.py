"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03857'
SCENE='E03857'
ROW={'origin': 'E03857', 'entrance_id': '103857', 'model': 'Cite9', 'sx': '1.405000056', 'sy': '0.933589399', 'sz': '0.933620682', 'shell_width': '23.379200927', 'shell_depth': '9.560275787', 'ground_storey_height': '3.488823584', 'upper_storey_height': '2.903463030', 'storeys': '3', 'door_width': '3.175300126', 'door_height': '2.559902132', 'door_local_x': '0.000000000', 'threshold_x': '3120.701549072', 'threshold_z': '2128.389376221', 'outward_x': '-0.349062752', 'outward_z': '0.937099352'}
PROFILE=['Foyer des herboristes des haies', 'Foyer des herboristes des haies', 'occupants partagent herbier et formes', 'foyer_des_herboristes_des_haies', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:herbbox:rake']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
