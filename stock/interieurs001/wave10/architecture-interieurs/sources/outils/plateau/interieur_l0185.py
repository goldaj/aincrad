"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0185'
SCENE='L0185'
ROW={'origin': 'L0185', 'entrance_id': '300185', 'model': 'Logette1', 'sx': '1.291607101', 'sy': '0.964100003', 'sz': '1.307468191', 'shell_width': '12.048111036', 'shell_depth': '8.242279478', 'ground_storey_height': '3.903640913', 'upper_storey_height': '3.192135111', 'storeys': '2', 'door_width': '2.384306708', 'door_height': '2.773715709', 'door_local_x': '-3.883862552', 'threshold_x': '2187.897125006', 'threshold_z': '3505.665215856', 'outward_x': '-0.772512052', 'outward_z': '-0.635000102'}
PROFILE=['Logette du jardinier des remparts', 'Jardinier des remparts', 'foyer et bureau de jardinier', 'gardenwork', 'herbier', 'outils', 'pots', '436046', '70b582', '916490', 'b6e3c4', '755a54', 'vie']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
