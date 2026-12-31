"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0012'
SCENE='L0012'
ROW={'origin': 'L0012', 'entrance_id': '300012', 'model': 'Logette5', 'sx': '1.400315046', 'sy': '0.945299983', 'sz': '1.310860753', 'shell_width': '13.062138752', 'shell_depth': '8.263666187', 'ground_storey_height': '3.827519631', 'upper_storey_height': '3.129888244', 'storeys': '2', 'door_width': '2.584981575', 'door_height': '2.719628051', 'door_local_x': '4.210747344', 'threshold_x': '2658.239012204', 'threshold_z': '3344.527291115', 'outward_x': '1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des deux apprentis de lecture', 'Foyer des deux apprentis de lecture', 'deux apprentis étudient les lettres ensemble', 'duo_read', 'volumes', 'effets', 'lettres', '4f3d32', 'a3865f', '475e6e', 'e8dcbc', '675675', 'vie']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
