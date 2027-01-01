"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03420'
SCENE='E03420'
ROW={'origin': 'E03420', 'entrance_id': '103420', 'model': 'Cite0', 'sx': '1.090000045', 'sy': '0.952525675', 'sz': '0.920689663', 'shell_width': '18.137600743', 'shell_depth': '9.427862153', 'ground_storey_height': '3.647220811', 'upper_storey_height': '2.962354850', 'storeys': '2', 'door_width': '2.463400101', 'door_height': '2.611825402', 'door_local_x': '0.000000000', 'threshold_x': '4498.550755615', 'threshold_z': '2020.162074890', 'outward_x': '0.354454235', 'outward_z': '-0.935073364'}
PROFILE=['Remise des brosses et époussettes de céramiste', 'Remise des brosses et époussettes de céramiste', 'occupants partagent effets et formes', 'remise_des_brosses_et_époussettes_de_céramiste', 'effets', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:duster:tilemodel']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
