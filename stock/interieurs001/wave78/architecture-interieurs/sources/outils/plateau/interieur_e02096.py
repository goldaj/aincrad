"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02096'
SCENE='E02096'
ROW={'origin': 'E02096', 'entrance_id': '102096', 'model': 'Cite5', 'sx': '1.049444455', 'sy': '1.061011314', 'sz': '0.926724135', 'shell_width': '17.462755731', 'shell_depth': '9.489655140', 'ground_storey_height': '3.964999282', 'upper_storey_height': '3.299745188', 'storeys': '3', 'door_width': '2.371744468', 'door_height': '2.909293024', 'door_local_x': '0.000000000', 'threshold_x': '1349.285937500', 'threshold_z': '1769.113576965', 'outward_x': '0.639841479', 'outward_z': '-0.768506917'}
PROFILE=['Cabinet des écritoires du petit atelier horticole', 'Cabinet des écritoires du petit atelier horticole', 'occupants partagent lettres et herbier', 'cabinet_des_écritoires_du_petit_atelier_horticole', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:writingcase:rake']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
