"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00683'
SCENE='E00683'
ROW={'origin': 'E00683', 'entrance_id': '100683', 'model': 'Cite4', 'sx': '1.130555520', 'sy': '1.055482268', 'sz': '0.939655176', 'shell_width': '18.812443855', 'shell_depth': '9.622069006', 'ground_storey_height': '4.041441605', 'upper_storey_height': '3.282549855', 'storeys': '2', 'door_width': '2.555055476', 'door_height': '2.894132380', 'door_local_x': '0.000000000', 'threshold_x': '3265.720194588', 'threshold_z': '1444.057321777', 'outward_x': '0.087329611', 'outward_z': '-0.996179471'}
PROFILE=['Maison des jeux aux toupies peintes', 'Maison des jeux aux toupies peintes', 'occupants partagent jetons et graphique', 'maison_des_jeux_aux_toupies_peintes', 'jetons', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:tilemodel']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
