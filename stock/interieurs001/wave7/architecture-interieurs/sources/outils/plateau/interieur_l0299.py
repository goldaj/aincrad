"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0299'
SCENE='L0299'
ROW={'origin': 'L0299', 'entrance_id': '300299', 'model': 'Logette5', 'sx': '1.229325561', 'sy': '0.982200027', 'sz': '1.320134285', 'shell_width': '11.467148830', 'shell_depth': '8.322126530', 'ground_storey_height': '3.976927907', 'upper_storey_height': '3.252064288', 'storeys': '2', 'door_width': '2.269334985', 'door_height': '2.825789476', 'door_local_x': '3.696581961', 'threshold_x': '3458.175871645', 'threshold_z': '3968.893110230', 'outward_x': '0.960779162', 'outward_z': '-0.277314626'}
PROFILE=['Logette des boîtes à souvenirs', 'Boîtes à souvenirs', 'artisan de petites boîtes de famille', 'boites_souvenirs', 'boites', 'coffres', 'souvenirs', '426c4a', '75c796', '665b85', 'b6e3c6', '755f56', 'atelier']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
