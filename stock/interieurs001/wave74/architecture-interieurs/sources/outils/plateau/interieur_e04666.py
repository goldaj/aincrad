"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04666'
SCENE='E04666'
ROW={'origin': 'E04666', 'entrance_id': '104666', 'model': 'Cite1', 'sx': '0.882777773', 'sy': '0.968859076', 'sz': '0.969827619', 'shell_width': '14.689422143', 'shell_depth': '9.931034820', 'ground_storey_height': '3.620626369', 'upper_storey_height': '3.013151728', 'storeys': '3', 'door_width': '1.995077767', 'door_height': '2.656611588', 'door_local_x': '0.000000000', 'threshold_x': '3542.656390076', 'threshold_z': '2265.221948853', 'outward_x': '-0.631082091', 'outward_z': '0.775716052'}
PROFILE=['Atelier des écritoires de modèles tissés', 'Atelier des écritoires de modèles tissés', 'occupants partagent lettres et formes', 'atelier_des_écritoires_de_modèles_tissés', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:writingcase:weavepanel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
