"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00371'
SCENE='E00371'
ROW={'origin': 'E00371', 'entrance_id': '100371', 'model': 'Cite8', 'sx': '1.424444410', 'sy': '1.008156896', 'sz': '1.110344816', 'shell_width': '23.702754978', 'shell_depth': '11.369930911', 'ground_storey_height': '3.860232753', 'upper_storey_height': '3.135367945', 'storeys': '2', 'door_width': '3.219244366', 'door_height': '2.764366208', 'door_local_x': '0.000000000', 'threshold_x': '2162.227088318', 'threshold_z': '1358.543818054', 'outward_x': '-0.508891177', 'outward_z': '0.860830860'}
PROFILE=['Atelier des modèles de porches de jardin de printemps', 'Atelier des modèles de porches de jardin de printemps', 'occupants partagent formes et herbier', 'atelier_des_modèles_de_porches_de_jardin_de_printemps', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:modelarch:rake']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
