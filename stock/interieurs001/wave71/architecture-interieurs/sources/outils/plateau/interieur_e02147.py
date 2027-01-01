"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02147'
SCENE='E02147'
ROW={'origin': 'E02147', 'entrance_id': '102147', 'model': 'Cite9', 'sx': '1.007222196', 'sy': '1.005885720', 'sz': '1.206034483', 'shell_width': '16.760177339', 'shell_depth': '12.349793110', 'ground_storey_height': '3.758994937', 'upper_storey_height': '3.128304590', 'storeys': '3', 'door_width': '2.276322163', 'door_height': '2.758138645', 'door_local_x': '0.000000000', 'threshold_x': '4408.314343872', 'threshold_z': '1787.310046387', 'outward_x': '-0.396026352', 'outward_z': '0.918239146'}
PROFILE=['Atelier des cloches de service des bibliothèques', 'Atelier des cloches de service des bibliothèques', 'occupants partagent lettres et effets', 'atelier_des_cloches_de_service_des_bibliothèques', 'lettres', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:bell:quillstand']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
