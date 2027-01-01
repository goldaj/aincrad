"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04253'
SCENE='E04253'
ROW={'origin': 'E04253', 'entrance_id': '104253', 'model': 'Cite3', 'sx': '1.201666664', 'sy': '1.154390097', 'sz': '0.900862046', 'shell_width': '19.995733287', 'shell_depth': '9.224827347', 'ground_storey_height': '4.145414837', 'upper_storey_height': '3.590153201', 'storeys': '3', 'door_width': '2.715766660', 'door_height': '3.165337645', 'door_local_x': '0.000000000', 'threshold_x': '1371.834721832', 'threshold_z': '2198.422750854', 'outward_x': '-0.426095105', 'outward_z': '0.904678375'}
PROFILE=['Atelier des brosses de peintres de portes', 'Atelier des brosses de peintres de portes', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres_de_portes', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:comb:tilemodel']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
