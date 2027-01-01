"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00233'
SCENE='E00233'
ROW={'origin': 'E00233', 'entrance_id': '100233', 'model': 'Cite2', 'sx': '0.737222241', 'sy': '1.001143098', 'sz': '1.069827606', 'shell_width': '12.267378082', 'shell_depth': '10.955034690', 'ground_storey_height': '4.035607828', 'upper_storey_height': '3.113555034', 'storeys': '2', 'door_width': '1.666122264', 'door_height': '2.745134374', 'door_local_x': '0.000000000', 'threshold_x': '3031.201994019', 'threshold_z': '1300.645997620', 'outward_x': '-0.618545519', 'outward_z': '-0.785748968'}
PROFILE=['Atelier des clochettes de réunion', 'Atelier des clochettes de réunion', 'occupants partagent formes et lettres', 'atelier_des_clochettes_de_réunion', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bell:writingcase']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
