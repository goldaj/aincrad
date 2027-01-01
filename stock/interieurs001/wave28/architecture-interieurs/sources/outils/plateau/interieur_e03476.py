"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03476'
SCENE='E03476'
ROW={'origin': 'E03476', 'entrance_id': '103476', 'model': 'Cite4', 'sx': '1.122777786', 'sy': '0.986276269', 'sz': '0.956896574', 'shell_width': '18.683022357', 'shell_depth': '9.798620917', 'ground_storey_height': '3.776451834', 'upper_storey_height': '3.067319196', 'storeys': '2', 'door_width': '2.537477796', 'door_height': '2.704369529', 'door_local_x': '0.000000000', 'threshold_x': '1347.315750275', 'threshold_z': '2032.300966797', 'outward_x': '0.350207389', 'outward_z': '-0.936672186'}
PROFILE=['Cercle des semis du printemps', 'Cercle des semis du printemps', 'occupants partagent herbier et formes', 'cercle_des_semis_du_printemps', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:seedbox:gardenlabel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
