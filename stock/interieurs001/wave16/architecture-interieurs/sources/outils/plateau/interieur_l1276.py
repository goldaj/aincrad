"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1276'
SCENE='L1276'
ROW={'origin': 'L1276', 'entrance_id': '301276', 'model': 'Logette5', 'sx': '1.588522553', 'sy': '0.989700019', 'sz': '1.463097334', 'shell_width': '14.817738379', 'shell_depth': '9.223365593', 'ground_storey_height': '4.007295378', 'upper_storey_height': '3.276896764', 'storeys': '2', 'door_width': '2.932412634', 'door_height': '2.847366956', 'door_local_x': '4.776687318', 'threshold_x': '2572.401990640', 'threshold_z': '3778.196610700', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des objets de collation', 'Logette des objets de collation', 'cuisinier prépare vaisselle locale', 'snack_objects', 'pain', 'effets', 'tasses', '594739', '9b826b', '65766c', 'e9dfcf', '44372c', 'chestdesk:breadboard:bottle']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
