"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00265'
SCENE='E00265'
ROW={'origin': 'E00265', 'entrance_id': '100265', 'model': 'Cite0', 'sx': '1.218333328', 'sy': '0.991698980', 'sz': '0.965517264', 'shell_width': '20.273066576', 'shell_depth': '9.886896780', 'ground_storey_height': '3.797215396', 'upper_storey_height': '3.084183829', 'storeys': '2', 'door_width': '2.753433321', 'door_height': '2.719238604', 'door_local_x': '0.000000000', 'threshold_x': '2946.758707275', 'threshold_z': '1312.812914124', 'outward_x': '-0.550480730', 'outward_z': '-0.834847870'}
PROFILE=["Atelier des modèles de porches de jardin d'été", "Atelier des modèles de porches de jardin d'été", 'occupants partagent formes et herbier', "atelier_des_modèles_de_porches_de_jardin_d'été", 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:modelarch:planter']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
