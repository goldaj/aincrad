"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01747'
SCENE='E01747'
ROW={'origin': 'E01747', 'entrance_id': '101747', 'model': 'Cite8', 'sx': '0.909444424', 'sy': '1.021979690', 'sz': '0.999137921', 'shell_width': '15.133155217', 'shell_depth': '10.231172307', 'ground_storey_height': '3.913160231', 'upper_storey_height': '3.178356835', 'storeys': '2', 'door_width': '2.055344399', 'door_height': '2.802268309', 'door_local_x': '0.000000000', 'threshold_x': '1807.260437927', 'threshold_z': '1705.844114380', 'outward_x': '0.451656318', 'outward_z': '0.892192003'}
PROFILE=['Atelier des carreaux de salles de halte fleurie', 'Atelier des carreaux de salles de halte fleurie', 'occupants partagent graphique et herbier', 'atelier_des_carreaux_de_salles_de_halte_fleurie', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:tilemodel:planter']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
