"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9 import construire as build,lancer
CLE='l0037'
SCENE='L0037'
ROW={'origin': 'L0037', 'entrance_id': '300037', 'model': 'Logette5', 'sx': '1.399074081', 'sy': '1.097000003', 'sz': '1.285454381', 'shell_width': '13.050563030', 'shell_depth': '8.103504419', 'ground_storey_height': '4.441753012', 'upper_storey_height': '3.632167009', 'storeys': '2', 'door_width': '2.582690754', 'door_height': '3.156069008', 'door_local_x': '4.207015762', 'threshold_x': '3492.814755514', 'threshold_z': '4468.125563644', 'outward_x': '0.382683351', 'outward_z': '0.923879566'}
PROFILE=['Foyer des lecteurs au calme', 'Foyer des lecteurs au calme', 'couple conserve lettres et supports de lecture', 'quiet_reading', 'volumes', 'effets', 'lettres', '594739', '9b826b', '6f728a', 'ded9ca', '44372c', 'shelf:bookrest:memorybox']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
