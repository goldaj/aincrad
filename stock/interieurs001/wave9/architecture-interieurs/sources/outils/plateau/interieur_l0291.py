"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0291'
SCENE='L0291'
ROW={'origin': 'L0291', 'entrance_id': '300291', 'model': 'Logette2', 'sx': '1.267222050', 'sy': '0.990000010', 'sz': '1.284051451', 'shell_width': '11.820647282', 'shell_depth': '8.094660350', 'ground_storey_height': '4.008510039', 'upper_storey_height': '3.277890032', 'storeys': '3', 'door_width': '2.339291904', 'door_height': '2.848230027', 'door_local_x': '3.810536704', 'threshold_x': '3283.381335284', 'threshold_z': '3869.474374378', 'outward_x': '0.382683665', 'outward_z': '0.923879436'}
PROFILE=['Logette : Boîtes à couture pliantes', 'Boîtes à couture pliantes', 'artisan voisin spécialisé en boîtes à couture pliantes', 'sewingbox', 'boites', 'réserve', 'textile', '505f78', '7088b5', 'a1736a', 'b6c3e3', '637554', 'atelier']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
