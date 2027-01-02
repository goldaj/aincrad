"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01361'
SCENE='E01361'
ROW={'origin': 'E01361', 'entrance_id': '101361', 'model': 'Cite5', 'sx': '1.004444468', 'sy': '0.941180885', 'sz': '0.848275882', 'shell_width': '16.713955945', 'shell_depth': '8.686345027', 'ground_storey_height': '3.517192967', 'upper_storey_height': '2.927072552', 'storeys': '3', 'door_width': '2.270044497', 'door_height': '2.580717986', 'door_local_x': '0.000000000', 'threshold_x': '2680.733814697', 'threshold_z': '1619.214250183', 'outward_x': '-0.305362932', 'outward_z': '-0.952236042'}
PROFILE=['Cabinet des peignes de plans de jardin', 'Cabinet des peignes de plans de jardin', 'occupants partagent formes et herbier', 'cabinet_des_peignes_de_plans_de_jardin', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:herbariumopen']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
