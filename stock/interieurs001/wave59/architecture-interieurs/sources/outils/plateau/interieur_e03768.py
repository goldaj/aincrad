"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03768'
SCENE='E03768'
ROW={'origin': 'E03768', 'entrance_id': '103768', 'model': 'Cite11', 'sx': '1.381666703', 'sy': '1.032880664', 'sz': '1.181034467', 'shell_width': '22.990933934', 'shell_depth': '12.093792939', 'ground_storey_height': '3.709074464', 'upper_storey_height': '3.212258865', 'storeys': '3', 'door_width': '3.122566748', 'door_height': '2.832158780', 'door_local_x': '0.000000000', 'threshold_x': '1081.915391750', 'threshold_z': '2098.951325684', 'outward_x': '0.052161663', 'outward_z': '-0.998638654'}
PROFILE=['Foyer des fabricants de paniers de marché aux graines', 'Foyer des fabricants de paniers de marché aux graines', 'occupants partagent formes et herbier', 'foyer_des_fabricants_de_paniers_de_marché_aux_graines', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:seedbox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
