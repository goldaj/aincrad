"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_2 import construire as build,lancer
CLE='l0115'
SCENE='L0115'
ROW={'origin': 'L0115', 'entrance_id': '300115', 'model': 'Logette3', 'sx': '1.387108587', 'sy': '1.069000006', 'sz': '1.246162993', 'shell_width': '12.938948899', 'shell_depth': '7.855811506', 'ground_storey_height': '4.328381023', 'upper_storey_height': '3.539459019', 'storeys': '3', 'door_width': '2.560602451', 'door_height': '3.075513016', 'door_local_x': '0.000000000', 'threshold_x': '3385.139541985', 'threshold_z': '3521.130023318', 'outward_x': '-0.707107125', 'outward_z': '-0.707106437'}
PROFILE=['Logette des mesures du marché', 'Logette des mesures du marché', 'artisan tient petit étal de mesures', 'market_measures', 'jetons', 'effets', 'formes', '63503c', 'a48764', '9a7567', 'e5dcc9', '504033', 'counter:scale:measure']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
