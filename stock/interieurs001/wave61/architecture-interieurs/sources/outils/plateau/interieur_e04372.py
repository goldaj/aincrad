"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04372'
SCENE='E04372'
ROW={'origin': 'E04372', 'entrance_id': '104372', 'model': 'Cite0', 'sx': '1.358888912', 'sy': '1.004437327', 'sz': '0.979310320', 'shell_width': '22.611911495', 'shell_depth': '10.028137673', 'ground_storey_height': '3.845990527', 'upper_storey_height': '3.123800088', 'storeys': '2', 'door_width': '3.071088941', 'door_height': '2.754167152', 'door_local_x': '0.000000000', 'threshold_x': '4146.504707489', 'threshold_z': '2218.168963928', 'outward_x': '-0.276308382', 'outward_z': '0.961069029'}
PROFILE=['Atelier des brosses de peintres de petites galeries', 'Atelier des brosses de peintres de petites galeries', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres_de_petites_galeries', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:comb:shuttle']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
