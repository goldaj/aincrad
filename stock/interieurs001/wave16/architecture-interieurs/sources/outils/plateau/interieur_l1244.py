"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l1244'
SCENE='L1244'
ROW={'origin': 'L1244', 'entrance_id': '301244', 'model': 'Logette5', 'sx': '1.578994393', 'sy': '1.049800038', 'sz': '1.496189475', 'shell_width': '14.728859701', 'shell_depth': '9.431978451', 'ground_storey_height': '4.250640355', 'upper_storey_height': '3.475887927', 'storeys': '2', 'door_width': '2.914823650', 'door_height': '3.020274710', 'door_local_x': '4.748036141', 'threshold_x': '2979.832043618', 'threshold_z': '3584.183911474', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des pots à plume', 'Logette des pots à plume', 'artisan des encriers et supports de carnet', 'quill_holder', 'plumes', 'effets', 'lettres', '735741', 'b18b5f', '6f728a', 'e5dcc9', '59422f', 'pairedplinth:quillstand:bottle']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
