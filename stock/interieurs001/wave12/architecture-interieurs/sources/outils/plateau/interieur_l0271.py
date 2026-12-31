"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0271'
SCENE='L0271'
ROW={'origin': 'L0271', 'entrance_id': '300271', 'model': 'Logette2', 'sx': '1.291352600', 'sy': '1.065700054', 'sz': '1.268745407', 'shell_width': '12.045737057', 'shell_depth': '7.998171049', 'ground_storey_height': '4.315019519', 'upper_storey_height': '3.528532879', 'storeys': '3', 'door_width': '2.383836901', 'door_height': '3.066019056', 'door_local_x': '3.883097270', 'threshold_x': '2518.369502898', 'threshold_z': '4526.195257906', 'outward_x': '0.849708553', 'outward_z': '0.527252667'}
PROFILE=['Logette des petits dessous de plat', 'Logette des petits dessous de plat', 'artisan de dessous de plat décoratifs', 'mat_stands', 'tasses', 'réserve', 'formes', '5d513c', 'b5af67', '5b5e8a', 'e0dcad', '685475', 'vie']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
