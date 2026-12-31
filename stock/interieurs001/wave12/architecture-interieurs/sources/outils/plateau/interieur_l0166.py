"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0166'
SCENE='L0166'
ROW={'origin': 'L0166', 'entrance_id': '300166', 'model': 'Logette2', 'sx': '1.289637804', 'sy': '1.018000007', 'sz': '1.316546202', 'shell_width': '12.029741436', 'shell_depth': '8.299507256', 'ground_storey_height': '4.121882027', 'upper_storey_height': '3.370598022', 'storeys': '3', 'door_width': '2.380671386', 'door_height': '2.928786019', 'door_local_x': '3.877940877', 'threshold_x': '3077.282481892', 'threshold_z': '4498.855320034', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Foyer des plaques de lecture', 'Foyer des plaques de lecture', 'artisan de supports de lecture', 'reading_plates', 'volumes', 'réserve', 'formes', '66415d', 'ad6387', '5b8a73', 'e0adc6', '547075', 'vie']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
