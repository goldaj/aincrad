"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l1309'
SCENE='L1309'
ROW={'origin': 'L1309', 'entrance_id': '301309', 'model': 'Logette5', 'sx': '1.534894228', 'sy': '0.967700005', 'sz': '1.462644815', 'shell_width': '14.317493359', 'shell_depth': '9.220512917', 'ground_storey_height': '3.918217319', 'upper_storey_height': '3.204054715', 'storeys': '2', 'door_width': '2.833414745', 'door_height': '2.784072913', 'door_local_x': '4.615426944', 'threshold_x': '3064.354545357', 'threshold_z': '2793.689790771', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer des bijoux décoratifs en perles', 'Foyer des bijoux décoratifs en perles', 'couple conserve ornements personnels', 'personal_beads', 'jetons', 'effets', 'boites', '634e44', 'a8845e', '566a7e', 'e3cab6', '5d5173', 'vie']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
