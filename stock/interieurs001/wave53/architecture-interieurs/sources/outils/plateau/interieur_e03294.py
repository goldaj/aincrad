"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03294'
SCENE='E03294'
ROW={'origin': 'E03294', 'entrance_id': '103294', 'model': 'Cite6', 'sx': '1.386111098', 'sy': '1.016992569', 'sz': '0.909482758', 'shell_width': '23.064888664', 'shell_depth': '9.313103438', 'ground_storey_height': '4.099497046', 'upper_storey_height': '3.162846889', 'storeys': '2', 'door_width': '3.132611081', 'door_height': '2.788593624', 'door_local_x': '0.000000000', 'threshold_x': '2470.196894226', 'threshold_z': '1995.103197021', 'outward_x': '-0.629862794', 'outward_z': '-0.776706418'}
PROFILE=['Atelier des mesures de consoles murales', 'Atelier des mesures de consoles murales', 'occupants partagent formes et graphique', 'atelier_des_mesures_de_consoles_murales', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:measure:moulding']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
