"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l1328'
SCENE='L1328'
ROW={'origin': 'L1328', 'entrance_id': '301328', 'model': 'Logette5', 'sx': '1.467860341', 'sy': '1.055299997', 'sz': '1.466767311', 'shell_width': '13.692201262', 'shell_depth': '9.246501129', 'ground_storey_height': '4.272909689', 'upper_storey_height': '3.494098291', 'storeys': '2', 'door_width': '2.709670190', 'door_height': '3.036098092', 'door_local_x': '4.413856046', 'threshold_x': '2536.703333056', 'threshold_z': '3753.576699078', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des souvenirs du premier étage', 'Logette des souvenirs du premier étage', 'habitants classent récits originaux non canoniques', 'floor_memories', 'souvenirs', 'effets', 'lettres', '636344', '94a15a', '776da1', 'dde3b6', '735172', 'vie']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
