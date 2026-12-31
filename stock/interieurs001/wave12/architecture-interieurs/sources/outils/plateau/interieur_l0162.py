"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0162'
SCENE='L0162'
ROW={'origin': 'L0162', 'entrance_id': '300162', 'model': 'Logette2', 'sx': '1.281614776', 'sy': '1.035699964', 'sz': '1.325792273', 'shell_width': '11.954902627', 'shell_depth': '8.357794487', 'ground_storey_height': '4.193549152', 'upper_storey_height': '3.429202579', 'storeys': '3', 'door_width': '2.365860876', 'door_height': '2.979708795', 'door_local_x': '3.853815630', 'threshold_x': '3381.801690169', 'threshold_z': '2644.146255407', 'outward_x': '-0.670426673', 'outward_z': '0.741975792'}
PROFILE=['Logette des godets à encre', 'Logette des godets à encre', 'copiste des notes personnelles', 'inkcups', 'plumes', 'réserve', 'lettres', '5c3c5d', 'a65e95', '537e5d', 'e0add4', '547572', 'vie']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
