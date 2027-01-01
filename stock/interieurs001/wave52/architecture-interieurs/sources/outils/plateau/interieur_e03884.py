"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03884'
SCENE='E03884'
ROW={'origin': 'E03884', 'entrance_id': '103884', 'model': 'Cite1', 'sx': '1.170000031', 'sy': '0.991224468', 'sz': '1.212069012', 'shell_width': '19.468800517', 'shell_depth': '12.411586681', 'ground_storey_height': '3.704205836', 'upper_storey_height': '3.082708095', 'storeys': '3', 'door_width': '2.644200070', 'door_height': '2.717937491', 'door_local_x': '0.000000000', 'threshold_x': '3191.738653107', 'threshold_z': '2121.620276489', 'outward_x': '0.243107140', 'outward_z': '-0.969999442'}
PROFILE=['Atelier des socles de bougies', 'Atelier des socles de bougies', 'occupants partagent formes et graphique', 'atelier_des_socles_de_bougies', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:modelarch']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
