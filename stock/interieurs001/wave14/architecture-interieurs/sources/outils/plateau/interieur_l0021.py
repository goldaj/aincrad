"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0021'
SCENE='L0021'
ROW={'origin': 'L0021', 'entrance_id': '300021', 'model': 'Logette5', 'sx': '1.381514372', 'sy': '0.936900020', 'sz': '1.320017842', 'shell_width': '12.886766065', 'shell_depth': '8.321392478', 'ground_storey_height': '3.793508180', 'upper_storey_height': '3.102075965', 'storeys': '2', 'door_width': '2.550275531', 'door_height': '2.695461357', 'door_local_x': '4.154213717', 'threshold_x': '3508.540818114', 'threshold_z': '4198.893882080', 'outward_x': '0.382683380', 'outward_z': '0.923879554'}
PROFILE=['Foyer du carnet de botanique', 'Foyer du carnet de botanique', 'apprentie note les plantes de balcon', 'botany_notebook', 'herbier', 'effets', 'lettres', '636144', 'a0a85e', '625e8a', 'e1e3b6', '715173', 'vie']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
