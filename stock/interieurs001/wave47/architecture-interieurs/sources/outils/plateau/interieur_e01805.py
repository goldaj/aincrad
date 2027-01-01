"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01805'
SCENE='E01805'
ROW={'origin': 'E01805', 'entrance_id': '101805', 'model': 'Cite11', 'sx': '1.170555591', 'sy': '1.054385900', 'sz': '1.016379279', 'shell_width': '19.478045031', 'shell_depth': '10.407723818', 'ground_storey_height': '3.786299769', 'upper_storey_height': '3.279140151', 'storeys': '3', 'door_width': '2.645455635', 'door_height': '2.891126139', 'door_local_x': '0.000000000', 'threshold_x': '3619.754923553', 'threshold_z': '1707.309985046', 'outward_x': '0.460199788', 'outward_z': '-0.887815384'}
PROFILE=['Maison des cueilleurs de balcon', 'Maison des cueilleurs de balcon', 'occupants partagent herbier et formes', 'maison_des_cueilleurs_de_balcon', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:rake:bottle']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
