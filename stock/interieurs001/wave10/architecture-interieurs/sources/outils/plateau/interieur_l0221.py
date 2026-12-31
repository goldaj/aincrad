"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0221'
SCENE='L0221'
ROW={'origin': 'L0221', 'entrance_id': '300221', 'model': 'Logette2', 'sx': '1.270075186', 'sy': '1.036800027', 'sz': '1.315061851', 'shell_width': '11.847261336', 'shell_depth': '8.290149910', 'ground_storey_height': '4.198003309', 'upper_storey_height': '3.432844889', 'storeys': '3', 'door_width': '2.344558794', 'door_height': '2.982873677', 'door_local_x': '3.819116085', 'threshold_x': '3384.748333638', 'threshold_z': '4519.261965792', 'outward_x': '-0.977268053', 'outward_z': '0.212007436'}
PROFILE=['Logette de la correspondante de guilde', 'Correspondante de guilde', 'foyer de liaison logistique sans équipement de combat', 'dispatch', 'courrier', 'sacoches', 'carte', '43605b', '6cadad', '7a545e', 'b6e0e3', '757254', 'vie']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
