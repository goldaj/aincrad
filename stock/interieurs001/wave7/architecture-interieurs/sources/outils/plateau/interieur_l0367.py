"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0367'
SCENE='L0367'
ROW={'origin': 'L0367', 'entrance_id': '300367', 'model': 'Logette5', 'sx': '1.225694652', 'sy': '1.076300025', 'sz': '1.283258948', 'shell_width': '11.433279716', 'shell_depth': '8.089664409', 'ground_storey_height': '4.357938801', 'upper_storey_height': '3.563629383', 'storeys': '2', 'door_width': '2.262632328', 'door_height': '3.096515172', 'door_local_x': '3.685663819', 'threshold_x': '3392.786514359', 'threshold_z': '2859.389199022', 'outward_x': '-0.979959489', 'outward_z': '0.199196886'}
PROFILE=['Atelier des mini-fenêtres en bois', 'Mini-fenêtres', 'artisan de maquettes de chambranles', 'mini_fenetres', 'maquette', 'coffres', 'formes', '54426c', '9568b0', '796654', 'd1b6e3', '567566', 'atelier']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
