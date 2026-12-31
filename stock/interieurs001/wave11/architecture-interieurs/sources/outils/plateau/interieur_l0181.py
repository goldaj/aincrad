"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0181'
SCENE='L0181'
ROW={'origin': 'L0181', 'entrance_id': '300181', 'model': 'Logette3', 'sx': '1.348751981', 'sy': '0.953999996', 'sz': '1.254245278', 'shell_width': '12.581158476', 'shell_depth': '7.906762231', 'ground_storey_height': '3.862745985', 'upper_storey_height': '3.158693987', 'storeys': '3', 'door_width': '2.489796156', 'door_height': '2.744657989', 'door_local_x': '0.000000000', 'threshold_x': '2566.882786740', 'threshold_z': '3255.348960041', 'outward_x': '-0.471319827', 'outward_z': '-0.881962369'}
PROFILE=['Logette du voyageur aux flacons', 'Logette du voyageur aux flacons', 'foyer de voyageur avec flacons et remises', 'bottle_home', 'pots', 'réserve', 'sacs', '3c5d5d', '6094ab', '6b4850', 'acd6e3', '757554', 'vie']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
