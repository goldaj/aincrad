"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l1332'
SCENE='L1332'
ROW={'origin': 'L1332', 'entrance_id': '301332', 'model': 'Logette4', 'sx': '1.460313082', 'sy': '1.085399985', 'sz': '1.442847013', 'shell_width': '13.621800426', 'shell_depth': '9.095707573', 'ground_storey_height': '4.394784541', 'upper_storey_height': '3.593759351', 'storeys': '3', 'door_width': '2.695737949', 'door_height': '3.122695758', 'door_local_x': '0.000000000', 'threshold_x': '2594.755857151', 'threshold_z': '2577.610108908', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des coupelles de souvenirs', 'Coupelles de souvenirs', 'potier de coupelles d’ornement personnelles', 'coupelles_souvenir', 'souvenirs', 'étagères', 'pots', '667347', '9bb86c', '6a899c', 'cce3b6', '755767', 'atelier']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
