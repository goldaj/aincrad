"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0424'
SCENE='L0424'
ROW={'origin': 'L0424', 'entrance_id': '300424', 'model': 'Logette1', 'sx': '1.146211390', 'sy': '0.991400003', 'sz': '1.157925444', 'shell_width': '10.691859849', 'shell_depth': '7.299561998', 'ground_storey_height': '4.014178614', 'upper_storey_height': '3.282525411', 'storeys': '2', 'door_width': '2.115906226', 'door_height': '2.852257810', 'door_local_x': '-3.446657651', 'threshold_x': '3188.332985029', 'threshold_z': '2530.732479165', 'outward_x': '0.782934070', 'outward_z': '0.622104687'}
PROFILE=['Foyer des petits souvenirs de bois', 'Foyer des petits souvenirs de bois', 'famille de collectionneurs de bois', 'wood_memories', 'souvenirs', 'effets', 'formes', '63503c', 'a48764', '627e78', 'e5dcc9', '504033', 'shelf:top:memorybox']
INDEX=10
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
