"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0144'
SCENE='L0144'
ROW={'origin': 'L0144', 'entrance_id': '300144', 'model': 'Logette1', 'sx': '1.292918694', 'sy': '1.049200058', 'sz': '1.324414249', 'shell_width': '12.060345573', 'shell_depth': '8.349107427', 'ground_storey_height': '4.248211035', 'upper_storey_height': '3.473901392', 'storeys': '2', 'door_width': '2.386727908', 'door_height': '3.018548567', 'door_local_x': '-3.887806511', 'threshold_x': '2509.379801366', 'threshold_z': '3484.331506982', 'outward_x': '-0.858333569', 'outward_z': '0.513092082'}
PROFILE=['Foyer du conteur des auberges', 'Conteur des auberges', 'conteur qui prépare des histoires pour les hôtes', 'storydesk', 'manuscrit', 'cahiers', 'plumes', '40573d', '6cad6d', '7d5c86', 'b6e3b9', '755457', 'vie']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
