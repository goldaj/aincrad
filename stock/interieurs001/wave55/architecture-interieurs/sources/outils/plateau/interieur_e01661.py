"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01661'
SCENE='E01661'
ROW={'origin': 'E01661', 'entrance_id': '101661', 'model': 'Cite7', 'sx': '0.911111101', 'sy': '1.022960186', 'sz': '0.904310344', 'shell_width': '15.160888725', 'shell_depth': '9.260137925', 'ground_storey_height': '3.673450028', 'upper_storey_height': '3.181406178', 'storeys': '3', 'door_width': '2.059111089', 'door_height': '2.804956830', 'door_local_x': '0.000000000', 'threshold_x': '2304.249044647', 'threshold_z': '1689.909768982', 'outward_x': '0.131564357', 'outward_z': '0.991307631'}
PROFILE=['Atelier des carreaux de foyer', 'Atelier des carreaux de foyer', 'occupants partagent graphique et formes', 'atelier_des_carreaux_de_foyer', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:tilemodel:candlestand']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
