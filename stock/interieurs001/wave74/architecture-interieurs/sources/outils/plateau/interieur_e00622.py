"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00622'
SCENE='E00622'
ROW={'origin': 'E00622', 'entrance_id': '100622', 'model': 'Cite5', 'sx': '1.099999991', 'sy': '1.032674670', 'sz': '1.229310352', 'shell_width': '18.303999852', 'shell_depth': '12.588138003', 'ground_storey_height': '3.859105243', 'upper_storey_height': '3.211618224', 'storeys': '3', 'door_width': '2.485999980', 'door_height': '2.831593946', 'door_local_x': '0.000000000', 'threshold_x': '4002.704238586', 'threshold_z': '1424.917524414', 'outward_x': '0.499546478', 'outward_z': '-0.866287087'}
PROFILE=['Atelier des peignes de jardin décoratif', 'Atelier des peignes de jardin décoratif', 'occupants partagent formes et herbier', 'atelier_des_peignes_de_jardin_décoratif', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
