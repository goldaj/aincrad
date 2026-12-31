"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0260'
SCENE='L0260'
ROW={'origin': 'L0260', 'entrance_id': '300260', 'model': 'Logette5', 'sx': '1.273207903', 'sy': '1.089800000', 'sz': '1.292411804', 'shell_width': '11.876483318', 'shell_depth': '8.147364014', 'ground_storey_height': '4.412600201', 'upper_storey_height': '3.608327801', 'storeys': '2', 'door_width': '2.350341789', 'door_height': '3.135354601', 'door_local_x': '3.828536164', 'threshold_x': '2584.780075181', 'threshold_z': '4526.110271703', 'outward_x': '-1.000000000', 'outward_z': '-0.000000673'}
PROFILE=['Logette : Supports de lecture', 'Supports de lecture', 'artisan voisin spécialisé en supports de lecture', 'bookrest', 'volumes', 'réserve', 'lettres', '507876', '75bdbb', '7e5369', 'b6e1e3', '757154', 'atelier']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
