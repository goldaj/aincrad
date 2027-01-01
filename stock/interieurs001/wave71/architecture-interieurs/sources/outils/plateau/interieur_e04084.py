"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04084'
SCENE='E04084'
ROW={'origin': 'E04084', 'entrance_id': '104084', 'model': 'Cite5', 'sx': '1.414999992', 'sy': '1.090477109', 'sz': '0.881034491', 'shell_width': '23.545599872', 'shell_depth': '9.021793184', 'ground_storey_height': '4.075112956', 'upper_storey_height': '3.391383809', 'storeys': '3', 'door_width': '3.197899983', 'door_height': '2.990088233', 'door_local_x': '0.000000000', 'threshold_x': '4585.261310730', 'threshold_z': '2168.526182251', 'outward_x': '0.492423544', 'outward_z': '0.870355705'}
PROFILE=['Remise des époussettes pour réserve de tissus', 'Remise des époussettes pour réserve de tissus', 'occupants partagent effets et formes', 'remise_des_époussettes_pour_réserve_de_tissus', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:duster:sewingbox']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
