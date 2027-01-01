"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01309'
SCENE='E01309'
ROW={'origin': 'E01309', 'entrance_id': '101309', 'model': 'Cite7', 'sx': '0.977777775', 'sy': '1.062788129', 'sz': '0.981896549', 'shell_width': '16.270222174', 'shell_depth': '10.054620660', 'ground_storey_height': '3.816472171', 'upper_storey_height': '3.305271081', 'storeys': '3', 'door_width': '2.209777771', 'door_height': '2.914165049', 'door_local_x': '0.000000000', 'threshold_x': '1605.812372589', 'threshold_z': '1606.382706299', 'outward_x': '-0.498790326', 'outward_z': '-0.866722684'}
PROFILE=['Atelier des toupies peintes à main', 'Atelier des toupies peintes à main', 'occupants partagent jetons et graphique', 'atelier_des_toupies_peintes_à_main', 'jetons', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:top:pigmenttray']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
