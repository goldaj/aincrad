"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e04556'
SCENE='E04556'
ROW={'origin': 'E04556', 'entrance_id': '104556', 'model': 'Cite8', 'sx': '1.117777803', 'sy': '0.928776026', 'sz': '1.221551752', 'shell_width': '18.599822648', 'shell_depth': '12.508689939', 'ground_storey_height': '3.556283403', 'upper_storey_height': '2.888493440', 'storeys': '2', 'door_width': '2.526177836', 'door_height': '2.546703863', 'door_local_x': '0.000000000', 'threshold_x': '2635.274575806', 'threshold_z': '2249.232905884', 'outward_x': '-0.562083388', 'outward_z': '0.827080567'}
PROFILE=['Cercle des souvenirs des artisans', 'Cercle des souvenirs des artisans', 'familles conservent souvenirs et banc de lecture', 'souvenirs_artisans', 'souvenirs', 'effets', 'volumes', '63503c', 'a48764', '6c8390', 'e9dfcf', '504033', 'lowcase:memorybox:bookrest']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
