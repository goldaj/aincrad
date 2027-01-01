"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00553'
SCENE='E00553'
ROW={'origin': 'E00553', 'entrance_id': '100553', 'model': 'Cite6', 'sx': '1.411111092', 'sy': '0.974632621', 'sz': '1.017241321', 'shell_width': '23.480888578', 'shell_depth': '10.416551129', 'ground_storey_height': '3.928744094', 'upper_storey_height': '3.031107451', 'storeys': '2', 'door_width': '3.189111069', 'door_height': '2.672442646', 'door_local_x': '0.000000000', 'threshold_x': '2002.430765514', 'threshold_z': '1413.513217163', 'outward_x': '0.044316847', 'outward_z': '0.999017526'}
PROFILE=['Cercle des journaux de promenade', 'Cercle des journaux de promenade', 'occupants partagent carte et volumes', 'cercle_des_journaux_de_promenade', 'carte', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:routeboard:ledgeropen']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
