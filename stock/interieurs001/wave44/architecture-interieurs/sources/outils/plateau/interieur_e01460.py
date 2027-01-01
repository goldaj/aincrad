"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01460'
SCENE='E01460'
ROW={'origin': 'E01460', 'entrance_id': '101460', 'model': 'Cite3', 'sx': '0.861666650', 'sy': '1.143747926', 'sz': '1.264655170', 'shell_width': '14.338133064', 'shell_depth': '12.950068941', 'ground_storey_height': '4.107198801', 'upper_storey_height': '3.557056049', 'storeys': '3', 'door_width': '1.947366630', 'door_height': '3.136156812', 'door_local_x': '0.000000000', 'threshold_x': '2096.251721802', 'threshold_z': '1650.636191406', 'outward_x': '-0.548001287', 'outward_z': '0.836477489'}
PROFILE=['Bureau des esquisses de pontonniers', 'Bureau des esquisses de pontonniers', 'occupants partagent carte et lettres', 'bureau_des_esquisses_de_pontonniers', 'carte', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bridge:ledgeropen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
