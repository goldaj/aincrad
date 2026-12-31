"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0190'
SCENE='L0190'
ROW={'origin': 'L0190', 'entrance_id': '300190', 'model': 'Logette1', 'sx': '1.351220580', 'sy': '0.972199976', 'sz': '1.246521135', 'shell_width': '12.604185570', 'shell_depth': '7.858069236', 'ground_storey_height': '3.936437705', 'upper_storey_height': '3.218954122', 'storeys': '2', 'door_width': '2.494353191', 'door_height': '2.797019332', 'door_local_x': '-4.063120284', 'threshold_x': '3264.278360000', 'threshold_z': '2511.571599350', 'outward_x': '-0.617722067', 'outward_z': '0.786396496'}
PROFILE=['Logette des souvenirs de jardins', 'Logette des souvenirs de jardins', 'famille de jardiniers amateurs', 'garden_memories', 'herbier', 'réserve', 'pots', '664541', 'a6785e', '4c6573', 'e0bfad', '555475', 'vie']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
