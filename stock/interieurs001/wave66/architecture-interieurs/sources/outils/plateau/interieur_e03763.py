"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03763'
SCENE='E03763'
ROW={'origin': 'E03763', 'entrance_id': '103763', 'model': 'Cite5', 'sx': '1.199444385', 'sy': '0.930728495', 'sz': '0.950000006', 'shell_width': '19.958754573', 'shell_depth': '9.728000062', 'ground_storey_height': '3.478132386', 'upper_storey_height': '2.894565620', 'storeys': '3', 'door_width': '2.710744311', 'door_height': '2.552057534', 'door_local_x': '0.000000000', 'threshold_x': '3871.364420166', 'threshold_z': '2108.951945801', 'outward_x': '-0.231408333', 'outward_z': '0.972856713'}
PROFILE=['Foyer des fabricants de paniers de prés', 'Foyer des fabricants de paniers de prés', 'occupants partagent formes et herbier', 'foyer_des_fabricants_de_paniers_de_prés', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:rake']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
