"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04905'
SCENE='E04905'
ROW={'origin': 'E04905', 'entrance_id': '104905', 'model': 'Cite9', 'sx': '1.246111097', 'sy': '1.110386729', 'sz': '1.132758614', 'shell_width': '20.735288648', 'shell_depth': '11.599448203', 'ground_storey_height': '4.149515207', 'upper_storey_height': '3.453302728', 'storeys': '3', 'door_width': '2.816211078', 'door_height': '3.044680412', 'door_local_x': '0.000000000', 'threshold_x': '1699.056271362', 'threshold_z': '2296.307993774', 'outward_x': '-0.619642044', 'outward_z': '-0.784884537'}
PROFILE=['Foyer des repas et coffrets à herbes', 'Foyer des repas et coffrets à herbes', 'occupants partagent effets et herbier', 'foyer_des_repas_et_coffrets_à_herbes', 'effets', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:breadboard:herbbox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
