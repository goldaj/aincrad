"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01452'
SCENE='E01452'
ROW={'origin': 'E01452', 'entrance_id': '101452', 'model': 'Cite8', 'sx': '1.013333316', 'sy': '1.050443888', 'sz': '1.240517211', 'shell_width': '16.861866373', 'shell_depth': '12.702896237', 'ground_storey_height': '4.022149646', 'upper_storey_height': '3.266880491', 'storeys': '2', 'door_width': '2.290133293', 'door_height': '2.880317140', 'door_local_x': '0.000000000', 'threshold_x': '2719.820272980', 'threshold_z': '1649.486875610', 'outward_x': '0.269256027', 'outward_z': '0.963068633'}
PROFILE=['Maison des peignes de bois', 'Maison des peignes de bois', 'occupants partagent formes et souvenirs', 'maison_des_peignes_de_bois', 'formes', 'effets', 'souvenirs', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:duster']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
