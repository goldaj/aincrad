"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0039'
SCENE='L0039'
ROW={'origin': 'L0039', 'entrance_id': '300039', 'model': 'Logette4', 'sx': '1.384467453', 'sy': '0.936900020', 'sz': '1.298781121', 'shell_width': '12.914312397', 'shell_depth': '8.187516185', 'ground_storey_height': '3.793508180', 'upper_storey_height': '3.102075965', 'storeys': '3', 'door_width': '2.555726917', 'door_height': '2.695461357', 'door_local_x': '0.000000000', 'threshold_x': '3520.734151917', 'threshold_z': '2643.771953864', 'outward_x': '0.983602913', 'outward_z': '-0.180347747'}
PROFILE=['Logette de la correspondance lointaine', 'Logette de la correspondance lointaine', 'famille qui garde lettres de voyage', 'far_letters', 'lettres', 'effets', 'souvenirs', '42613d', '63ab66', '69476e', 'bce8c4', '755756', 'vie']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
