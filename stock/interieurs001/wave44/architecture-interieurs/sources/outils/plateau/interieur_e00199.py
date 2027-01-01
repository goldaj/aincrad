"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00199'
SCENE='E00199'
ROW={'origin': 'E00199', 'entrance_id': '100199', 'model': 'Cite11', 'sx': '1.253333380', 'sy': '1.105593204', 'sz': '0.992241366', 'shell_width': '20.855467446', 'shell_depth': '10.160551588', 'ground_storey_height': '3.970185197', 'upper_storey_height': '3.438394866', 'storeys': '3', 'door_width': '2.832533439', 'door_height': '3.031536567', 'door_local_x': '0.000000000', 'threshold_x': '3050.064220276', 'threshold_z': '1288.385865479', 'outward_x': '-0.569996740', 'outward_z': '-0.821646954'}
PROFILE=['Atelier des modèles de pivots', 'Atelier des modèles de pivots', 'occupants partagent formes et graphique', 'atelier_des_modèles_de_pivots', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:modelarch:top']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
