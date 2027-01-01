"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03387'
SCENE='E03387'
ROW={'origin': 'E03387', 'entrance_id': '103387', 'model': 'Cite11', 'sx': '0.877777775', 'sy': '1.160587907', 'sz': '1.081896569', 'shell_width': '14.606222183', 'shell_depth': '11.078620864', 'ground_storey_height': '4.167671173', 'upper_storey_height': '3.609428390', 'storeys': '3', 'door_width': '1.983777772', 'door_height': '3.182332041', 'door_local_x': '0.000000000', 'threshold_x': '1848.537016296', 'threshold_z': '2022.460658264', 'outward_x': '-0.670297140', 'outward_z': '0.742092814'}
PROFILE=['Foyer des fabricants de paniers de marché aux graines de fleurs', 'Foyer des fabricants de paniers de marché aux graines de fleurs', 'occupants partagent formes et herbier', 'foyer_des_fabricants_de_paniers_de_marché_aux_graines_de_fleurs', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:braidframe:seedbox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
