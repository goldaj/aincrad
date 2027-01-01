"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03849'
SCENE='E03849'
ROW={'origin': 'E03849', 'entrance_id': '103849', 'model': 'Cite10', 'sx': '1.189444455', 'sy': '1.020417929', 'sz': '0.932758648', 'shell_width': '19.792355731', 'shell_depth': '9.551448558', 'ground_storey_height': '4.113304671', 'upper_storey_height': '3.173499758', 'storeys': '2', 'door_width': '2.688144468', 'door_height': '2.797985960', 'door_local_x': '0.000000000', 'threshold_x': '2584.231154480', 'threshold_z': '2125.383356934', 'outward_x': '0.590746495', 'outward_z': '0.806857223'}
PROFILE=['Cercle des lecteurs de cartes', 'Cercle des lecteurs de cartes', 'occupants partagent volumes et carte', 'cercle_des_lecteurs_de_cartes', 'volumes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bookrest:routeboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
