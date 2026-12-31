"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0117'
SCENE='L0117'
ROW={'origin': 'L0117', 'entrance_id': '300117', 'model': 'Logette4', 'sx': '1.306126503', 'sy': '1.032999992', 'sz': '1.322183877', 'shell_width': '12.183548021', 'shell_depth': '8.335047163', 'ground_storey_height': '4.182616969', 'upper_storey_height': '3.420262975', 'storeys': '3', 'door_width': '2.411109525', 'door_height': '2.971940978', 'door_local_x': '0.000000000', 'threshold_x': '2147.354628268', 'threshold_z': '2564.174974308', 'outward_x': '0.441035713', 'outward_z': '-0.897489554'}
PROFILE=['Logette des attaches de rideaux', 'Attaches de rideaux', 'artisan d’attaches et cordons décoratifs', 'rideaux_attaches', 'cordes', 'étagères', 'bobines', '6c6042', 'b8b16c', '547970', 'e3ddb6', '6f5675', 'atelier']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
