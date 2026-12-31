"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l1300'
SCENE='L1300'
ROW={'origin': 'L1300', 'entrance_id': '301300', 'model': 'Logette5', 'sx': '1.574687004', 'sy': '1.034800053', 'sz': '1.443056464', 'shell_width': '14.688680374', 'shell_depth': '9.097027950', 'ground_storey_height': '4.189905413', 'upper_storey_height': '3.426222974', 'storeys': '2', 'door_width': '2.906872210', 'door_height': '2.977119751', 'door_local_x': '4.735083821', 'threshold_x': '2985.078833821', 'threshold_z': '3663.818533506', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des petits outils de jardin', 'Logette des petits outils de jardin', 'artisan des outils domestiques de jardin', 'garden_tools2', 'formes', 'effets', 'pots', '594739', '9b826b', '927b64', 'ded9ca', '44372c', 'counter:rake:gardenlabel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
