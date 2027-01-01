"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01868'
SCENE='E01868'
ROW={'origin': 'E01868', 'entrance_id': '101868', 'model': 'Cite5', 'sx': '1.181666618', 'sy': '1.042050242', 'sz': '1.199137924', 'shell_width': '19.662932516', 'shell_depth': '12.279172342', 'ground_storey_height': '3.894141756', 'upper_storey_height': '3.240776254', 'storeys': '3', 'door_width': '2.670566556', 'door_height': '2.857301765', 'door_local_x': '0.000000000', 'threshold_x': '1804.143683777', 'threshold_z': '1719.636668091', 'outward_x': '-0.501057699', 'outward_z': '-0.865413879'}
PROFILE=['Atelier des décors de poteries en bandes de fleurs', 'Atelier des décors de poteries en bandes de fleurs', 'occupants partagent formes et graphique', 'atelier_des_décors_de_poteries_en_bandes_de_fleurs', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:braidframe:bottle']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
