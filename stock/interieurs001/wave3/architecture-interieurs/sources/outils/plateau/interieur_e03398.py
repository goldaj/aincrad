"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e03398'
SCENE='E03398'
ROW={'origin': 'E03398', 'entrance_id': '103398', 'model': 'Cite9', 'sx': '1.047222222', 'sy': '1.065556645', 'sz': '1.211206901', 'shell_width': '17.425777767', 'shell_depth': '12.402758662', 'ground_storey_height': '3.981985184', 'upper_storey_height': '3.313881167', 'storeys': '3', 'door_width': '2.366722221', 'door_height': '2.921756322', 'door_local_x': '0.000000000', 'threshold_x': '1908.493662109', 'threshold_z': '2025.832625122', 'outward_x': '-0.696038106', 'outward_z': '0.718004843'}
PROFILE=['Maison des amateurs de chemins secrets imaginés', 'Chemins imaginés', 'amis qui dessinent des itinéraires fictifs', 'cartes_triptyque', 'carte', 'coffres', 'plans', '624b3e', 'b49870', '546d66', 'ded7ba', '8a6875', 'cabinet']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
