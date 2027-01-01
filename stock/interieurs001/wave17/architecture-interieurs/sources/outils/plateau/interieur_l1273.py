"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1273'
SCENE='L1273'
ROW={'origin': 'L1273', 'entrance_id': '301273', 'model': 'Logette5', 'sx': '1.594667196', 'sy': '1.111099958', 'sz': '1.459337234', 'shell_width': '14.875055607', 'shell_depth': '9.199661926', 'ground_storey_height': '4.498843732', 'upper_storey_height': '3.678851962', 'storeys': '2', 'door_width': '2.943755644', 'door_height': '3.196634580', 'door_local_x': '4.795164259', 'threshold_x': '2547.234866631', 'threshold_z': '3989.510274798', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des loisirs de lecture', 'Logette des loisirs de lecture', 'foyer garde ses livres et chandelles', 'home_reading', 'volumes', 'effets', 'bougies', '63503c', 'a48764', '6d795e', 'e8e0d2', '504033', 'shelf:bookrest:candlestand']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
