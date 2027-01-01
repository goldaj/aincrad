"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04205'
SCENE='E04205'
ROW={'origin': 'E04205', 'entrance_id': '104205', 'model': 'Cite8', 'sx': '1.402777731', 'sy': '1.042856097', 'sz': '0.949137954', 'shell_width': '23.342221436', 'shell_depth': '9.719172650', 'ground_storey_height': '3.993095996', 'upper_storey_height': '3.243282462', 'storeys': '2', 'door_width': '3.170277671', 'door_height': '2.859511419', 'door_local_x': '0.000000000', 'threshold_x': '1420.466058044', 'threshold_z': '2189.803920288', 'outward_x': '-0.400029149', 'outward_z': '0.916502417'}
PROFILE=['Atelier des modèles de cours', 'Atelier des modèles de cours', 'occupants partagent maquette et carte', 'atelier_des_modèles_de_cours', 'maquette', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:modelarch:routeboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
