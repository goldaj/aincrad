"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00713'
SCENE='E00713'
ROW={'origin': 'E00713', 'entrance_id': '100713', 'model': 'Cite11', 'sx': '0.932222240', 'sy': '1.121253848', 'sz': '1.214655203', 'shell_width': '15.512178074', 'shell_depth': '12.438069278', 'ground_storey_height': '4.026422568', 'upper_storey_height': '3.487099468', 'storeys': '3', 'door_width': '2.106822263', 'door_height': '3.074478051', 'door_local_x': '0.000000000', 'threshold_x': '1944.755220032', 'threshold_z': '1461.327077026', 'outward_x': '-0.491207825', 'outward_z': '0.871042406'}
PROFILE=['Remise des époussettes de céramistes', 'Remise des époussettes de céramistes', 'occupants partagent effets et formes', 'remise_des_époussettes_de_céramistes', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:tilemodel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
