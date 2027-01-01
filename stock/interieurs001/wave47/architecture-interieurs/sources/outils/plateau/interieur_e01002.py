"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01002'
SCENE='E01002'
ROW={'origin': 'E01002', 'entrance_id': '101002', 'model': 'Cite1', 'sx': '0.871111122', 'sy': '0.959586740', 'sz': '0.862068968', 'shell_width': '14.495289069', 'shell_depth': '8.827586237', 'ground_storey_height': '3.585975646', 'upper_storey_height': '2.984314760', 'storeys': '3', 'door_width': '1.968711136', 'door_height': '2.631186840', 'door_local_x': '0.000000000', 'threshold_x': '2594.030457916', 'threshold_z': '1530.295327759', 'outward_x': '-0.457563572', 'outward_z': '-0.889176910'}
PROFILE=['Atelier des cordons de lanternes', 'Atelier des cordons de lanternes', 'occupants partagent formes et graphique', 'atelier_des_cordons_de_lanternes', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:braidframe:candlestand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
