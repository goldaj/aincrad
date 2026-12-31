"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0501'
SCENE='L0501'
ROW={'origin': 'L0501', 'entrance_id': '300501', 'model': 'Logette0', 'sx': '1.097500311', 'sy': '1.001500010', 'sz': '1.136810592', 'shell_width': '10.237482897', 'shell_depth': '7.166453971', 'ground_storey_height': '4.055073542', 'upper_storey_height': '3.315966535', 'storeys': '3', 'door_width': '2.025985573', 'door_height': '2.881315530', 'door_local_x': '0.000000000', 'threshold_x': '3441.173305835', 'threshold_z': '3892.753449347', 'outward_x': '-0.707107161', 'outward_z': '0.707106401'}
PROFILE=['Logette du jardin de fenêtre', 'Logette du jardin de fenêtre', 'amis préparent petits bacs de plantes', 'window_plants2', 'pots', 'effets', 'herbier', '594739', '9b826b', '927b64', 'ded9ca', '44372c', 'counter:planter:seedbox']
INDEX=17
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
