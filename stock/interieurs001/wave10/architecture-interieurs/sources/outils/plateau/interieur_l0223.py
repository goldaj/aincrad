"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0223'
SCENE='L0223'
ROW={'origin': 'L0223', 'entrance_id': '300223', 'model': 'Logette3', 'sx': '1.305134058', 'sy': '0.955999970', 'sz': '1.277583599', 'shell_width': '12.174290493', 'shell_depth': '8.053887009', 'ground_storey_height': '3.870843880', 'upper_storey_height': '3.165315902', 'storeys': '3', 'door_width': '2.409277471', 'door_height': '2.750411915', 'door_local_x': '0.000000000', 'threshold_x': '2611.621249855', 'threshold_z': '3293.174073582', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des familles de voyageurs', 'Familles de voyageurs', 'famille qui garde ses souvenirs de route', 'travel', 'souvenirs', 'souvenirs', 'carte', '496669', '70a4b5', '865d5c', 'b6d5e3', '717554', 'vie']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
