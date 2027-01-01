"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00381'
SCENE='E00381'
ROW={'origin': 'E00381', 'entrance_id': '100381', 'model': 'Cite5', 'sx': '0.701666685', 'sy': '1.108408213', 'sz': '1.001724143', 'shell_width': '11.675733637', 'shell_depth': '10.257655228', 'ground_storey_height': '4.142121491', 'upper_storey_height': '3.447149541', 'storeys': '3', 'door_width': '1.585766708', 'door_height': '3.039255319', 'door_local_x': '0.000000000', 'threshold_x': '2372.641725769', 'threshold_z': '1352.148685913', 'outward_x': '0.573576430', 'outward_z': '-0.819152048'}
PROFILE=['Atelier des modèles de porches', 'Atelier des modèles de porches', 'occupants partagent formes et graphique', 'atelier_des_modèles_de_porches', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:modelarch:writingcase']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
