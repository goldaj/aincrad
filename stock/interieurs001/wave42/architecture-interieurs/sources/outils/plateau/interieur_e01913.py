"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01913'
SCENE='E01913'
ROW={'origin': 'E01913', 'entrance_id': '101913', 'model': 'Cite0', 'sx': '0.816666662', 'sy': '1.072358608', 'sz': '1.144827588', 'shell_width': '13.589333255', 'shell_depth': '11.723034502', 'ground_storey_height': '4.106061111', 'upper_storey_height': '3.335035272', 'storeys': '2', 'door_width': '1.845666656', 'door_height': '2.940407304', 'door_local_x': '0.000000000', 'threshold_x': '1827.648772278', 'threshold_z': '1741.539167786', 'outward_x': '0.530363227', 'outward_z': '0.847770516'}
PROFILE=['Maison des préparateurs de goûters', 'Maison des préparateurs de goûters', 'occupants partagent formes et lettres', 'maison_des_préparateurs_de_goûters', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:breadboard:scale']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
