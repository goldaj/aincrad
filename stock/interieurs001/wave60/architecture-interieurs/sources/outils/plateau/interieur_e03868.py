"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03868'
SCENE='E03868'
ROW={'origin': 'E03868', 'entrance_id': '103868', 'model': 'Cite9', 'sx': '1.373888855', 'sy': '1.062770724', 'sz': '1.168965470', 'shell_width': '22.861510540', 'shell_depth': '11.970206415', 'ground_storey_height': '3.971574197', 'upper_storey_height': '3.305216953', 'storeys': '3', 'door_width': '3.104988811', 'door_height': '2.914117326', 'door_local_x': '0.000000000', 'threshold_x': '2063.375934753', 'threshold_z': '2120.091691895', 'outward_x': '-0.465151107', 'outward_z': '-0.885231296'}
PROFILE=['Foyer des fabricants de paniers de marché aux pains', 'Foyer des fabricants de paniers de marché aux pains', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_paniers_de_marché_aux_pains', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:braidframe:breadboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
