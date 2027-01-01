"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04195'
SCENE='E04195'
ROW={'origin': 'E04195', 'entrance_id': '104195', 'model': 'Cite4', 'sx': '0.770555542', 'sy': '1.024225712', 'sz': '1.034482744', 'shell_width': '12.822044217', 'shell_depth': '10.593103303', 'ground_storey_height': '3.921760251', 'upper_storey_height': '3.185341964', 'storeys': '2', 'door_width': '1.741455525', 'door_height': '2.808426902', 'door_local_x': '0.000000000', 'threshold_x': '3830.177501068', 'threshold_z': '2178.586816406', 'outward_x': '0.299706908', 'outward_z': '-0.954031325'}
PROFILE=['Maison des souvenirs de promenade', 'Maison des souvenirs de promenade', 'occupants partagent souvenirs et carte', 'maison_des_souvenirs_de_promenade', 'souvenirs', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:memorybox:routeboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
