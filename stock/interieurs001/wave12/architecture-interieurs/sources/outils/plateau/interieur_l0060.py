"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0060'
SCENE='L0060'
ROW={'origin': 'L0060', 'entrance_id': '300060', 'model': 'Logette5', 'sx': '1.353144796', 'sy': '1.046499968', 'sz': '1.316011966', 'shell_width': '12.622134658', 'shell_depth': '8.296139431', 'ground_storey_height': '4.237278369', 'upper_storey_height': '3.464961393', 'storeys': '2', 'door_width': '2.497905294', 'door_height': '3.010780407', 'door_local_x': '4.068906402', 'threshold_x': '3399.779202347', 'threshold_z': '4118.143564643', 'outward_x': '-0.975188069', 'outward_z': '0.221378026'}
PROFILE=['Foyer de la trame des rubans', 'Foyer de la trame des rubans', 'artisan de petites bandes tissées', 'ribbon_frame', 'textile', 'réserve', 'cordes', '4b5436', '8fbd6c', '7f6295', 'c3e0ad', '75546e', 'vie']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
