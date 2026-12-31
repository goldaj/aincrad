"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9 import construire as build,lancer
CLE='l0218'
SCENE='L0218'
ROW={'origin': 'L0218', 'entrance_id': '300218', 'model': 'Logette2', 'sx': '1.302600741', 'sy': '0.995400012', 'sz': '1.283953428', 'shell_width': '12.150659716', 'shell_depth': '8.094042412', 'ground_storey_height': '4.030374647', 'upper_storey_height': '3.295769438', 'storeys': '3', 'door_width': '2.404600969', 'door_height': '2.863765833', 'door_local_x': '3.916920429', 'threshold_x': '2891.768627848', 'threshold_z': '3553.859959859', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des petits récipients du voyage', 'Logette des petits récipients du voyage', 'artisan des bouteilles et étuis inertes', 'travel_vessels', 'pots', 'effets', 'sacs', '594739', '9b826b', '927b64', 'ded9ca', '44372c', 'shelf:bottle:clasp']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
