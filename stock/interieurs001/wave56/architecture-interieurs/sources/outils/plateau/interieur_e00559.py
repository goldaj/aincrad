"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00559'
SCENE='E00559'
ROW={'origin': 'E00559', 'entrance_id': '100559', 'model': 'Cite11', 'sx': '1.018888922', 'sy': '1.103745461', 'sz': '0.835344809', 'shell_width': '16.954311655', 'shell_depth': '8.553930843', 'ground_storey_height': '3.963549949', 'upper_storey_height': '3.432648382', 'storeys': '3', 'door_width': '2.302688963', 'door_height': '3.026470053', 'door_local_x': '0.000000000', 'threshold_x': '3260.808296471', 'threshold_z': '1406.167693176', 'outward_x': '0.107131754', 'outward_z': '-0.994244833'}
PROFILE=['Atelier des modèles de porches de jardin', 'Atelier des modèles de porches de jardin', 'occupants partagent formes et herbier', 'atelier_des_modèles_de_porches_de_jardin', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:modelarch:planter']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
