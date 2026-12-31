"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0365'
SCENE='L0365'
ROW={'origin': 'L0365', 'entrance_id': '300365', 'model': 'Logette1', 'sx': '1.219815729', 'sy': '0.997699976', 'sz': '1.290235404', 'shell_width': '11.378441123', 'shell_depth': '8.133643984', 'ground_storey_height': '4.039687203', 'upper_storey_height': '3.303384620', 'storeys': '2', 'door_width': '2.251779836', 'door_height': '2.870382831', 'door_local_x': '-3.667985898', 'threshold_x': '2373.033947994', 'threshold_z': '3930.087826382', 'outward_x': '0.382682734', 'outward_z': '-0.923879822'}
PROFILE=['Logette des rubans de livres', 'Rubans de livres', 'artisan de rubans et liens de recueils', 'rubans_livres', 'cordes', 'réserve', 'volumes', '433d63', '9475c7', '6e544c', 'c5b6e3', '56755e', 'atelier']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
