"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0353'
SCENE='L0353'
ROW={'origin': 'L0353', 'entrance_id': '300353', 'model': 'Logette2', 'sx': '1.279764894', 'sy': '0.944800019', 'sz': '1.242753197', 'shell_width': '11.937646932', 'shell_depth': '7.834316151', 'ground_storey_height': '3.825495278', 'upper_storey_height': '3.128232864', 'storeys': '3', 'door_width': '2.362445995', 'door_height': '2.718189655', 'door_local_x': '3.848253037', 'threshold_x': '3531.047027775', 'threshold_z': '2910.798422998', 'outward_x': '0.382682726', 'outward_z': '0.923879825'}
PROFILE=['Foyer du carnet de visite', 'Foyer du carnet de visite', 'couple consigne visiteurs et lieux', 'visit_notebook', 'lettres', 'effets', 'carte', '453752', '935ea8', '739565', 'd3b6e3', '517364', 'vie']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
