"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04338'
SCENE='E04338'
ROW={'origin': 'E04338', 'entrance_id': '104338', 'model': 'Cite1', 'sx': '0.722777760', 'sy': '1.025658727', 'sz': '1.187931085', 'shell_width': '12.027021930', 'shell_depth': '12.164414307', 'ground_storey_height': '3.832886662', 'upper_storey_height': '3.189798640', 'storeys': '3', 'door_width': '1.633477738', 'door_height': '2.812356229', 'door_local_x': '0.000000000', 'threshold_x': '4837.233476257', 'threshold_z': '2213.808822632', 'outward_x': '0.521754319', 'outward_z': '0.853095792'}
PROFILE=['Maison des scribes du marché', 'Maison des scribes du marché', 'occupants partagent lettres et carte', 'maison_des_scribes_du_marché', 'lettres', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:quillstand:ledgeropen']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
