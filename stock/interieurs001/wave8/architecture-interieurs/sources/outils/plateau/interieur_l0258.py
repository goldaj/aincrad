"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0258'
SCENE='L0258'
ROW={'origin': 'L0258', 'entrance_id': '300258', 'model': 'Logette1', 'sx': '1.251536489', 'sy': '1.040699959', 'sz': '1.315824866', 'shell_width': '11.674332365', 'shell_depth': '8.294959957', 'ground_storey_height': '4.213794133', 'upper_storey_height': '3.445757564', 'storeys': '2', 'door_width': '2.310336358', 'door_height': '2.994093781', 'door_local_x': '-3.763370221', 'threshold_x': '2546.793645095', 'threshold_z': '3202.265607263', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des petits recueils reliés', 'Recueils reliés', 'artisan de petits livres reliés', 'recueils_relies', 'volumes', 'réserve', 'lettres', '3c6153', '6cb8a1', '8c6a9c', 'b6e3db', '756f57', 'atelier']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
