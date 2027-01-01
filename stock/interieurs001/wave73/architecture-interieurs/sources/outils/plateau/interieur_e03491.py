"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03491'
SCENE='E03491'
ROW={'origin': 'E03491', 'entrance_id': '103491', 'model': 'Cite11', 'sx': '0.703333328', 'sy': '1.130870700', 'sz': '0.875000009', 'shell_width': '11.703466583', 'shell_depth': '8.960000090', 'ground_storey_height': '4.060956683', 'upper_storey_height': '3.517007877', 'storeys': '3', 'door_width': '1.589533322', 'door_height': '3.100847459', 'door_local_x': '0.000000000', 'threshold_x': '3917.518911896', 'threshold_z': '2044.176918335', 'outward_x': '-0.259156202', 'outward_z': '0.965835422'}
PROFILE=['Maison des cloches et époussettes de la réserve', 'Maison des cloches et époussettes de la réserve', 'occupants partagent formes et effets', 'maison_des_cloches_et_époussettes_de_la_réserve', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:bell:duster']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
