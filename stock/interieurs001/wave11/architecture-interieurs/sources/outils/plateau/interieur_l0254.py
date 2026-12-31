"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0254'
SCENE='L0254'
ROW={'origin': 'L0254', 'entrance_id': '300254', 'model': 'Logette4', 'sx': '1.246286582', 'sy': '1.082000017', 'sz': '1.323815407', 'shell_width': '11.625361235', 'shell_depth': '8.345332327', 'ground_storey_height': '4.381018070', 'upper_storey_height': '3.582502057', 'storeys': '3', 'door_width': '2.300645030', 'door_height': '3.112914049', 'door_local_x': '0.000000000', 'threshold_x': '3097.627578403', 'threshold_z': '2972.721207394', 'outward_x': '0.024606824', 'outward_z': '0.999697206'}
PROFILE=['Logette du mélange des couleurs', 'Logette du mélange des couleurs', 'artiste de couleurs ornementales fictives', 'color_mix', 'graphique', 'réserve', 'formes', '5d3c50', 'b2647d', '67996d', 'e3acc1', '546875', 'vie']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
