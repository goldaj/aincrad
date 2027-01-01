"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00150'
SCENE='E00150'
ROW={'origin': 'E00150', 'entrance_id': '100150', 'model': 'Cite2', 'sx': '0.717777792', 'sy': '1.028878212', 'sz': '1.012931055', 'shell_width': '11.943822459', 'shell_depth': '10.372414003', 'ground_storey_height': '4.147408072', 'upper_storey_height': '3.199811239', 'storeys': '2', 'door_width': '1.622177810', 'door_height': '2.821184057', 'door_local_x': '0.000000000', 'threshold_x': '2689.432131195', 'threshold_z': '1266.181035156', 'outward_x': '0.328207254', 'outward_z': '-0.944605737'}
PROFILE=['Bureau des intendants de mobilier', 'Bureau des intendants de mobilier', 'occupants partagent lettres et formes', 'bureau_des_intendants_de_mobilier', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:ledgeropen:duster']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
