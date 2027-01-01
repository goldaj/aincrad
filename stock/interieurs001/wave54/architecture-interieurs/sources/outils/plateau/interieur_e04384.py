"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04384'
SCENE='E04384'
ROW={'origin': 'E04384', 'entrance_id': '104384', 'model': 'Cite6', 'sx': '1.268888890', 'sy': '0.981903195', 'sz': '1.229310354', 'shell_width': '21.114311130', 'shell_depth': '12.588138024', 'ground_storey_height': '3.958051781', 'upper_storey_height': '3.053718938', 'storeys': '2', 'door_width': '2.867688891', 'door_height': '2.692378562', 'door_local_x': '0.000000000', 'threshold_x': '3516.476411743', 'threshold_z': '2220.347447815', 'outward_x': '-0.672625164', 'outward_z': '0.739983371'}
PROFILE=['Atelier des brosses de teinturiers', 'Atelier des brosses de teinturiers', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_teinturiers', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:comb:tilemodel']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
