"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00526'
SCENE='E00526'
ROW={'origin': 'E00526', 'entrance_id': '100526', 'model': 'Cite9', 'sx': '1.198888887', 'sy': '1.021715164', 'sz': '1.265517274', 'shell_width': '19.949511081', 'shell_depth': '12.958896888', 'ground_storey_height': '3.818149569', 'upper_storey_height': '3.177534161', 'storeys': '3', 'door_width': '2.709488885', 'door_height': '2.801542980', 'door_local_x': '0.000000000', 'threshold_x': '2407.545610657', 'threshold_z': '1396.851732178', 'outward_x': '0.573433468', 'outward_z': '-0.819252133'}
PROFILE=['Foyer des messagers de la rive', 'Foyer des messagers de la rive', 'occupants partagent carte et lettres', 'foyer_des_messagers_de_la_rive', 'carte', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bridge:quillstand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
