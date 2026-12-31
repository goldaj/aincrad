"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l1337'
SCENE='L1337'
ROW={'origin': 'L1337', 'entrance_id': '301337', 'model': 'Logette0', 'sx': '1.218063712', 'sy': '0.940400004', 'sz': '1.244376898', 'shell_width': '11.362098307', 'shell_depth': '7.844551964', 'ground_storey_height': '3.807679618', 'upper_storey_height': '3.113664415', 'storeys': '3', 'door_width': '2.248545613', 'door_height': '2.705530813', 'door_local_x': '0.000000000', 'threshold_x': '2600.438477921', 'threshold_z': '2623.977626362', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des amis de la lecture du soir', 'Lecture du soir', 'amis qui lisent à la lueur de lampes', 'nightreading', 'volumes', 'cahiers', 'lanternes', '586949', '7ba667', '8b74a8', 'c2e3b6', '755462', 'vie']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
