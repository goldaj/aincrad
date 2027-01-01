"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1418'
SCENE='L1418'
ROW={'origin': 'L1418', 'entrance_id': '301418', 'model': 'Logette1', 'sx': '1.130235791', 'sy': '0.940900028', 'sz': '1.186189294', 'shell_width': '10.542839460', 'shell_depth': '7.477737309', 'ground_storey_height': '3.809704212', 'upper_storey_height': '3.115319992', 'storeys': '2', 'door_width': '2.086415271', 'door_height': '2.706969380', 'door_local_x': '-3.398619024', 'threshold_x': '3074.098451288', 'threshold_z': '3405.678810061', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des repas de voisinage', 'Logette des repas de voisinage', 'famille prépare collations partagées', 'neighbor_snacks', 'pain', 'effets', 'tasses', '594739', '9b826b', '6c8390', 'e9dfcf', '44372c', 'counter:breadboard:bottle']
INDEX=19
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
