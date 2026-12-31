"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0371'
SCENE='L0371'
ROW={'origin': 'L0371', 'entrance_id': '300371', 'model': 'Logette4', 'sx': '1.235769690', 'sy': '1.094400048', 'sz': '1.269521607', 'shell_width': '11.527259670', 'shell_depth': '8.003064211', 'ground_storey_height': '4.431225795', 'upper_storey_height': '3.623558560', 'storeys': '3', 'door_width': '2.281230848', 'door_height': '3.148588939', 'door_local_x': '0.000000000', 'threshold_x': '3313.258383102', 'threshold_z': '3066.522843982', 'outward_x': '-0.952129369', 'outward_z': '-0.305695378'}
PROFILE=['Foyer du voyage à deux', 'Foyer du voyage à deux', 'couple prépare objets personnels du trajet', 'travel_pair', 'souvenirs', 'effets', 'sacs', '624463', '99568e', '4e7354', 'e3b6de', '517373', 'vie']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
