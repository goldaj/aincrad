"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04001'
SCENE='E04001'
ROW={'origin': 'E04001', 'entrance_id': '104001', 'model': 'Cite4', 'sx': '1.251666625', 'sy': '1.024275899', 'sz': '0.960344842', 'shell_width': '20.827732647', 'shell_depth': '9.833931182', 'ground_storey_height': '3.921952417', 'upper_storey_height': '3.185498046', 'storeys': '2', 'door_width': '2.828766573', 'door_height': '2.808564515', 'door_local_x': '0.000000000', 'threshold_x': '1707.444647675', 'threshold_z': '2146.035576172', 'outward_x': '-0.322430916', 'outward_z': '-0.946592998'}
PROFILE=['Cercle des soirées lecture et collation', 'Cercle des soirées lecture et collation', 'occupants partagent tasses et volumes', 'soirées_lecture_et_collation', 'tasses', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:breadboard:bookrest']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
