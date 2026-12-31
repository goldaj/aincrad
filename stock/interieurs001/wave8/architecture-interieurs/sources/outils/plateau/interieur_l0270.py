"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0270'
SCENE='L0270'
ROW={'origin': 'L0270', 'entrance_id': '300270', 'model': 'Logette5', 'sx': '1.251923293', 'sy': '0.979300022', 'sz': '1.308982583', 'shell_width': '11.677940474', 'shell_depth': '8.251826205', 'ground_storey_height': '3.965185790', 'upper_storey_height': '3.242462373', 'storeys': '2', 'door_width': '2.311050398', 'door_height': '2.817446164', 'door_local_x': '3.764533341', 'threshold_x': '3169.868728536', 'threshold_z': '4584.556487064', 'outward_x': '0.999657324', 'outward_z': '-0.026176990'}
PROFILE=['Atelier des ferrures de coffres', 'Ferrures de coffres', 'artisan de ferrures ornementales inertes', 'ferrures_coffres', 'cles', 'coffres', 'etuis', '426a64', '71bfbb', '6b4b6e', 'b6e0e3', '757557', 'atelier']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
