"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0245'
SCENE='L0245'
ROW={'origin': 'L0245', 'entrance_id': '300245', 'model': 'Logette5', 'sx': '1.297815129', 'sy': '0.951399982', 'sz': '1.275571287', 'shell_width': '12.106019522', 'shell_depth': '8.041201393', 'ground_storey_height': '3.852218527', 'upper_storey_height': '3.150085340', 'storeys': '2', 'door_width': '2.395766728', 'door_height': '2.737177748', 'door_local_x': '3.902530093', 'threshold_x': '3232.968130130', 'threshold_z': '2442.071990451', 'outward_x': '0.648518348', 'outward_z': '-0.761199023'}
PROFILE=['Foyer des amoureux de la musique', 'Amoureux de musique', 'couple lecteur de notation originale fictive', 'music', 'manuscrit', 'cahiers', 'plumes', '494e69', '6c6dad', 'a89b74', 'b8b6e3', '587554', 'vie']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
