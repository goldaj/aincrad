"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01132'
SCENE='E01132'
ROW={'origin': 'E01132', 'entrance_id': '101132', 'model': 'Cite0', 'sx': '1.241111111', 'sy': '1.071417212', 'sz': '1.073275876', 'shell_width': '20.652088879', 'shell_depth': '10.990344965', 'ground_storey_height': '4.102456507', 'upper_storey_height': '3.332107531', 'storeys': '2', 'door_width': '2.804911110', 'door_height': '2.937825997', 'door_local_x': '0.000000000', 'threshold_x': '1612.511241455', 'threshold_z': '1571.389767761', 'outward_x': '0.477005348', 'outward_z': '0.878900391'}
PROFILE=['Bureau des étalons de dents de peigne', 'Bureau des étalons de dents de peigne', 'occupants partagent formes et graphique', 'bureau_des_étalons_de_dents_de_peigne', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:slate']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
