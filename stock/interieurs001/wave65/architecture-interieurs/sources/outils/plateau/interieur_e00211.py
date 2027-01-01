"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00211'
SCENE='E00211'
ROW={'origin': 'E00211', 'entrance_id': '100211', 'model': 'Cite1', 'sx': '1.282222235', 'sy': '1.051857829', 'sz': '1.039655153', 'shell_width': '21.336177990', 'shell_depth': '10.646068770', 'ground_storey_height': '3.930792707', 'upper_storey_height': '3.271277848', 'storeys': '3', 'door_width': '2.897822251', 'door_height': '2.884194167', 'door_local_x': '0.000000000', 'threshold_x': '3206.655872803', 'threshold_z': '1291.347332153', 'outward_x': '0.371205777', 'outward_z': '-0.928550629'}
PROFILE=['Atelier des modèles de porches de jardin nocturne', 'Atelier des modèles de porches de jardin nocturne', 'occupants partagent formes et herbier', 'atelier_des_modèles_de_porches_de_jardin_nocturne', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:modelarch:rake']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
