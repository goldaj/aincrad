"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03121'
SCENE='E03121'
ROW={'origin': 'E03121', 'entrance_id': '103121', 'model': 'Cite7', 'sx': '1.099444458', 'sy': '1.025984287', 'sz': '0.837931029', 'shell_width': '18.294755787', 'shell_depth': '8.580413734', 'ground_storey_height': '3.684309576', 'upper_storey_height': '3.190811133', 'storeys': '3', 'door_width': '2.484744476', 'door_height': '2.813248916', 'door_local_x': '0.000000000', 'threshold_x': '2247.219690857', 'threshold_z': '1969.794046021', 'outward_x': '-0.258819044', 'outward_z': '0.965925827'}
PROFILE=['Foyer des fabricants de paniers de marché aux fioles', 'Foyer des fabricants de paniers de marché aux fioles', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_paniers_de_marché_aux_fioles', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:bottle']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
