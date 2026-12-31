"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l1253'
SCENE='L1253'
ROW={'origin': 'L1253', 'entrance_id': '301253', 'model': 'Logette5', 'sx': '1.527142048', 'sy': '0.978799999', 'sz': '1.543125033', 'shell_width': '14.245181023', 'shell_depth': '9.727860210', 'ground_storey_height': '3.963161195', 'upper_storey_height': '3.240806796', 'storeys': '2', 'door_width': '2.819104220', 'door_height': '2.816007596', 'door_local_x': '4.592116138', 'threshold_x': '2770.009606552', 'threshold_z': '3686.692215384', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette du carnet des saisons', 'Logette du carnet des saisons', 'amateur de botanique saisonnière', 'seasons_book', 'herbier', 'effets', 'lettres', '63444f', 'b0636f', '65958d', 'e3b6c0', '515c73', 'vie']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
