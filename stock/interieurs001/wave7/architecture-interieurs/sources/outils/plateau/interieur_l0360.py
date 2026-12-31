"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0360'
SCENE='L0360'
ROW={'origin': 'L0360', 'entrance_id': '300360', 'model': 'Logette5', 'sx': '1.247560709', 'sy': '1.023499966', 'sz': '1.267478719', 'shell_width': '11.637246291', 'shell_depth': '7.990185846', 'ground_storey_height': '4.144151361', 'upper_storey_height': '3.388808386', 'storeys': '2', 'door_width': '2.302997068', 'door_height': '2.944609401', 'door_local_x': '3.751415051', 'threshold_x': '2291.298409117', 'threshold_z': '3672.455508667', 'outward_x': '0.707106877', 'outward_z': '0.707106686'}
PROFILE=['Atelier des coupelles de table', 'Coupelles de table', 'potier de coupelles pour repas et décors', 'coupelles_table', 'tasses', 'étagères', 'pots', '484b75', '7b71bf', '9c6b6c', 'bab6e3', '567557', 'atelier']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
