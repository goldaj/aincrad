"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0383'
SCENE='L0383'
ROW={'origin': 'L0383', 'entrance_id': '300383', 'model': 'Logette5', 'sx': '1.233706576', 'sy': '1.041200042', 'sz': '1.246164173', 'shell_width': '11.508014941', 'shell_depth': '7.855818946', 'ground_storey_height': '4.215818969', 'upper_storey_height': '3.447413338', 'storeys': '2', 'door_width': '2.277422339', 'door_height': '2.995532520', 'door_local_x': '3.709755674', 'threshold_x': '2529.073008077', 'threshold_z': '2593.499717933', 'outward_x': '0.707106660', 'outward_z': '0.707106902'}
PROFILE=['Atelier des tissus de voyage', 'Tissus de voyage', 'artisan des petits tissus pour voyageur', 'tissus_voyage', 'textile', 'réserve', 'sacs', '603d63', 'bf71b6', '908f63', 'e3b6df', '567575', 'atelier']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
