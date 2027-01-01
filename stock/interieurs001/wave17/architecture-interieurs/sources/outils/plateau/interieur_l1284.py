"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1284'
SCENE='L1284'
ROW={'origin': 'L1284', 'entrance_id': '301284', 'model': 'Logette5', 'sx': '1.598107100', 'sy': '0.964800000', 'sz': '1.445925832', 'shell_width': '14.907143024', 'shell_depth': '9.115116444', 'ground_storey_height': '3.906475201', 'upper_storey_height': '3.194452801', 'storeys': '2', 'door_width': '2.950105706', 'door_height': '2.775729601', 'door_local_x': '4.805508048', 'threshold_x': '2921.867616910', 'threshold_z': '3669.684482275', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette des souvenirs de la cité', 'Logette des souvenirs de la cité', 'habitants conservent petits récits non canoniques', 'city_memories', 'souvenirs', 'effets', 'lettres', '594739', '9b826b', '6c8390', 'e9dfcf', '44372c', 'framed:memorybox:quillstand']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
