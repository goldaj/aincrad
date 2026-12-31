"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l1339'
SCENE='L1339'
ROW={'origin': 'L1339', 'entrance_id': '301339', 'model': 'Logette4', 'sx': '1.224836946', 'sy': '1.108800054', 'sz': '1.236739516', 'shell_width': '11.425279028', 'shell_depth': '7.796405910', 'ground_storey_height': '4.489531417', 'upper_storey_height': '3.671236977', 'storeys': '3', 'door_width': '2.261049001', 'door_height': '3.190017754', 'door_local_x': '0.000000000', 'threshold_x': '2888.318838060', 'threshold_z': '3315.090089165', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Atelier des garnitures de chaises', 'Garnitures de chaises', 'artisan de détails textiles et coussins', 'garnitures_chaises', 'textile', 'rangement', 'rouleaux', '5c6c42', '85b068', '637c90', 'c9e3b6', '755666', 'atelier']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
