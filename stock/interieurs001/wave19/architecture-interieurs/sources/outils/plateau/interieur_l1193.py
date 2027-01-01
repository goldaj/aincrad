"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1193'
SCENE='L1193'
ROW={'origin': 'L1193', 'entrance_id': '301193', 'model': 'Logette0', 'sx': '1.600007892', 'sy': '0.978699982', 'sz': '1.518949032', 'shell_width': '14.924873613', 'shell_depth': '9.575454697', 'ground_storey_height': '3.962756228', 'upper_storey_height': '3.240475641', 'storeys': '3', 'door_width': '2.953614568', 'door_height': '2.815719849', 'door_local_x': '0.000000000', 'threshold_x': '3114.689567574', 'threshold_z': '3781.030030861', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des maquettes d arches', 'Foyer des maquettes d arches', 'apprenti civil étudie petits assemblages', 'maquettes_arches', 'maquette', 'effets', 'plans', '574b41', '988776', '6c8390', 'e9dfcf', '463b33', 'framed:bridge:moulding']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
