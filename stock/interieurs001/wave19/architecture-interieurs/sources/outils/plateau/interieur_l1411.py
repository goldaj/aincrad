"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1411'
SCENE='L1411'
ROW={'origin': 'L1411', 'entrance_id': '301411', 'model': 'Logette1', 'sx': '1.163110971', 'sy': '0.992999971', 'sz': '1.187611461', 'shell_width': '10.849499142', 'shell_depth': '7.486702648', 'ground_storey_height': '4.020656882', 'upper_storey_height': '3.287822904', 'storeys': '2', 'door_width': '2.147102853', 'door_height': '2.856860916', 'door_local_x': '-3.497474691', 'threshold_x': '2746.906167394', 'threshold_z': '4042.296688950', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette du repas des visiteurs', 'Logette du repas des visiteurs', 'habitants partagent boissons et pain', 'repas_visiteurs', 'pain', 'effets', 'tasses', '6a5546', 'ac9674', '9a7567', 'e5dcc9', '554437', 'counter:breadboard:bottle']
INDEX=19
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
