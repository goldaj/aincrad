"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00432'
SCENE='E00432'
ROW={'origin': 'E00432', 'entrance_id': '100432', 'model': 'Cite7', 'sx': '1.343888898', 'sy': '1.051753044', 'sz': '0.919827605', 'shell_width': '22.362311256', 'shell_depth': '9.419034675', 'ground_storey_height': '3.776845181', 'upper_storey_height': '3.270951967', 'storeys': '3', 'door_width': '3.037188909', 'door_height': '2.883906847', 'door_local_x': '0.000000000', 'threshold_x': '2329.972143555', 'threshold_z': '1368.724059143', 'outward_x': '0.580134463', 'outward_z': '-0.814520721'}
PROFILE=['Remise des époussettes des cartographes', 'Remise des époussettes des cartographes', 'occupants partagent effets et carte', 'remise_des_époussettes_des_cartographes', 'effets', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:routeboard']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
