"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1173'
SCENE='L1173'
ROW={'origin': 'L1173', 'entrance_id': '301173', 'model': 'Logette5', 'sx': '1.596649885', 'sy': '1.005900025', 'sz': '1.537183881', 'shell_width': '14.893550129', 'shell_depth': '9.690407185', 'ground_storey_height': '4.072889203', 'upper_storey_height': '3.330534984', 'storeys': '2', 'door_width': '2.947415688', 'door_height': '2.893974373', 'door_local_x': '4.801126205', 'threshold_x': '2709.148450320', 'threshold_z': '3686.901225444', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des souvenirs des récoltes', 'Foyer des souvenirs des récoltes', 'famille conserve petites graines et herbier', 'harvest_memories', 'herbier', 'effets', 'souvenirs', '63503c', 'a48764', '87697e', 'e8e0d2', '504033', 'chestdesk:herbbox:seedbox']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
