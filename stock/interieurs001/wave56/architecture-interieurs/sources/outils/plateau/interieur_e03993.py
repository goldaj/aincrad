"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03993'
SCENE='E03993'
ROW={'origin': 'E03993', 'entrance_id': '103993', 'model': 'Cite3', 'sx': '1.240555501', 'sy': '0.980558932', 'sz': '1.085344845', 'shell_width': '20.642843536', 'shell_depth': '11.113931213', 'ground_storey_height': '3.521187124', 'upper_storey_height': '3.049538278', 'storeys': '3', 'door_width': '2.803655432', 'door_height': '2.688692591', 'door_local_x': '0.000000000', 'threshold_x': '4016.691542206', 'threshold_z': '2153.940749512', 'outward_x': '-0.249873065', 'outward_z': '0.968278602'}
PROFILE=['Foyer des fabricants de paniers de repas', 'Foyer des fabricants de paniers de repas', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_paniers_de_repas', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:breadboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
