"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l1312'
SCENE='L1312'
ROW={'origin': 'L1312', 'entrance_id': '301312', 'model': 'Logette1', 'sx': '1.470225573', 'sy': '0.996900022', 'sz': '1.523659229', 'shell_width': '13.714264141', 'shell_depth': '9.605147781', 'ground_storey_height': '4.036448189', 'upper_storey_height': '3.300735973', 'storeys': '2', 'door_width': '2.714036407', 'door_height': '2.868081363', 'door_local_x': '-4.420968297', 'threshold_x': '2561.139732007', 'threshold_z': '3945.261056282', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette du maître des archives privées', 'Logette du maître des archives privées', 'lecteur trie ses notes personnelles', 'private_records', 'dossiers', 'effets', 'lettres', '524637', 'b09b63', '5e698a', 'e3d4b6', '655173', 'vie']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
