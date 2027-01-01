"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03259'
SCENE='E03259'
ROW={'origin': 'E03259', 'entrance_id': '103259', 'model': 'Cite1', 'sx': '0.786666680', 'sy': '1.012870073', 'sz': '0.821551728', 'shell_width': '13.090133555', 'shell_depth': '8.412689690', 'ground_storey_height': '3.785095464', 'upper_storey_height': '3.150025928', 'storeys': '3', 'door_width': '1.777866697', 'door_height': '2.777289741', 'door_local_x': '0.000000000', 'threshold_x': '1925.334411011', 'threshold_z': '1995.937801514', 'outward_x': '-0.614698271', 'outward_z': '0.788762344'}
PROFILE=['Maison des sonneurs de cour', 'Maison des sonneurs de cour', 'occupants partagent lettres et formes', 'maison_des_sonneurs_de_cour', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bell:candlestand']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
