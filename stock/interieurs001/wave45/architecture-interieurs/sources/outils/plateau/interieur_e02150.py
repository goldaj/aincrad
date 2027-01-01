"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02150'
SCENE='E02150'
ROW={'origin': 'E02150', 'entrance_id': '102150', 'model': 'Cite11', 'sx': '0.967777768', 'sy': '1.119298816', 'sz': '0.981034453', 'shell_width': '16.103822058', 'shell_depth': '10.045792800', 'ground_storey_height': '4.019402047', 'upper_storey_height': '3.481019317', 'storeys': '3', 'door_width': '2.187177755', 'door_height': '3.069117353', 'door_local_x': '0.000000000', 'threshold_x': '2476.319037323', 'threshold_z': '1777.051210327', 'outward_x': '-0.097756596', 'outward_z': '-0.995210354'}
PROFILE=['Atelier des brosses de peintres', 'Atelier des brosses de peintres', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_peintres', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:comb:pigmenttray']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
