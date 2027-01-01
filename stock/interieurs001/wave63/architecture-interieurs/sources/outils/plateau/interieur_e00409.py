"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00409'
SCENE='E00409'
ROW={'origin': 'E00409', 'entrance_id': '100409', 'model': 'Cite0', 'sx': '1.037777777', 'sy': '1.057946801', 'sz': '0.866379281', 'shell_width': '17.268622203', 'shell_depth': '8.871723834', 'ground_storey_height': '4.050878302', 'upper_storey_height': '3.290214552', 'storeys': '2', 'door_width': '2.345377775', 'door_height': '2.900890129', 'door_local_x': '0.000000000', 'threshold_x': '2382.753301086', 'threshold_z': '1370.224840088', 'outward_x': '-0.506485320', 'outward_z': '0.862248584'}
PROFILE=["Atelier des modèles de porches de jardin d'automne", "Atelier des modèles de porches de jardin d'automne", 'occupants partagent formes et herbier', "atelier_des_modèles_de_porches_de_jardin_d'automne", 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:modelarch:planter']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
