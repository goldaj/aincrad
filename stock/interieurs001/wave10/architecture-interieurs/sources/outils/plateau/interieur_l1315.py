"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l1315'
SCENE='L1315'
ROW={'origin': 'L1315', 'entrance_id': '301315', 'model': 'Logette4', 'sx': '1.490857959', 'sy': '0.982699990', 'sz': '1.491897702', 'shell_width': '13.906723040', 'shell_depth': '9.404923115', 'ground_storey_height': '3.978952261', 'upper_storey_height': '3.253719668', 'storeys': '3', 'door_width': '2.752123792', 'door_height': '2.827227872', 'door_local_x': '0.000000000', 'threshold_x': '2536.414725943', 'threshold_z': '3918.010011302', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer du dessinateur de jardins', 'Dessinateur jardins', 'habitant qui conçoit des jardins ornementaux', 'gardenplan', 'plans', 'croquis', 'herbier', '586043', '849e62', '756c9d', 'cde3b6', '75546b', 'vie']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
