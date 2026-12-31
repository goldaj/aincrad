"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l1316'
SCENE='L1316'
ROW={'origin': 'L1316', 'entrance_id': '301316', 'model': 'Logette1', 'sx': '1.452819824', 'sy': '0.963999987', 'sz': '1.530558705', 'shell_width': '13.551903320', 'shell_depth': '9.648642078', 'ground_storey_height': '3.903235946', 'upper_storey_height': '3.191803956', 'storeys': '2', 'door_width': '2.681905396', 'door_height': '2.773427962', 'door_local_x': '-4.368629211', 'threshold_x': '2868.979388471', 'threshold_z': '3677.731470021', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des étuis de voyage', 'Foyer des étuis de voyage', 'famille range étuis et fermoirs', 'travel_cases', 'sacs', 'effets', 'boites', '5b543e', '999656', '656795', 'e3deb6', '6c5173', 'vie']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
