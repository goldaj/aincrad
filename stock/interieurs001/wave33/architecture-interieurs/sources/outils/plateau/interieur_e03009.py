"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03009'
SCENE='E03009'
ROW={'origin': 'E03009', 'entrance_id': '103009', 'model': 'Cite2', 'sx': '0.805555554', 'sy': '1.026826978', 'sz': '0.974137944', 'shell_width': '13.404444411', 'shell_depth': '9.975172549', 'ground_storey_height': '4.139139547', 'upper_storey_height': '3.193431901', 'storeys': '2', 'door_width': '1.820555551', 'door_height': '2.815559573', 'door_local_x': '0.000000000', 'threshold_x': '2301.850622253', 'threshold_z': '1946.637680969', 'outward_x': '-0.497125393', 'outward_z': '0.867678710'}
PROFILE=['Maison des souvenirs de voyage', 'Maison des souvenirs de voyage', 'occupants partagent souvenirs et carte', 'maison_des_souvenirs_de_voyage', 'souvenirs', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:memorybox:routeboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
