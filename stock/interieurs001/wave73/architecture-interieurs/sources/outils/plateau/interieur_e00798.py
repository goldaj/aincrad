"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00798'
SCENE='E00798'
ROW={'origin': 'E00798', 'entrance_id': '100798', 'model': 'Cite9', 'sx': '1.098333324', 'sy': '1.067172527', 'sz': '1.225862011', 'shell_width': '18.276266504', 'shell_depth': '12.552826989', 'ground_storey_height': '3.988023735', 'upper_storey_height': '3.318906560', 'storeys': '3', 'door_width': '2.482233311', 'door_height': '2.926187070', 'door_local_x': '0.000000000', 'threshold_x': '1797.107253418', 'threshold_z': '1476.307769775', 'outward_x': '-0.532580892', 'outward_z': '-0.846379107'}
PROFILE=['Cabinet des peignes de voyageurs', 'Cabinet des peignes de voyageurs', 'occupants partagent formes et carte', 'cabinet_des_peignes_de_voyageurs', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:routeboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
