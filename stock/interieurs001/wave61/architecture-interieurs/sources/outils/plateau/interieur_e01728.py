"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01728'
SCENE='E01728'
ROW={'origin': 'E01728', 'entrance_id': '101728', 'model': 'Cite8', 'sx': '0.985555552', 'sy': '1.080731034', 'sz': '1.099137921', 'shell_width': '16.399644381', 'shell_depth': '11.255172309', 'ground_storey_height': '4.138119130', 'upper_storey_height': '3.361073517', 'storeys': '2', 'door_width': '2.227355547', 'door_height': '2.963364496', 'door_local_x': '0.000000000', 'threshold_x': '3767.856601563', 'threshold_z': '1702.482568970', 'outward_x': '-0.389766973', 'outward_z': '0.920913517'}
PROFILE=['Maison des copistes de récits de métiers de jardin', 'Maison des copistes de récits de métiers de jardin', 'occupants partagent lettres et herbier', 'maison_des_copistes_de_récits_de_métiers_de_jardin', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:planter']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
