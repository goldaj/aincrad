"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0243'
SCENE='L0243'
ROW={'origin': 'L0243', 'entrance_id': '300243', 'model': 'Logette3', 'sx': '1.259758428', 'sy': '0.996500015', 'sz': '1.314675285', 'shell_width': '11.751026616', 'shell_depth': '8.287712998', 'ground_storey_height': '4.034828562', 'upper_storey_height': '3.299411551', 'storeys': '3', 'door_width': '2.325514058', 'door_height': '2.866930544', 'door_local_x': '0.000000000', 'threshold_x': '2365.820746775', 'threshold_z': '3819.738646820', 'outward_x': '-0.545224299', 'outward_z': '0.838290203'}
PROFILE=['Atelier des coussins brodés', 'Coussins brodés', 'artisan de coussins et textiles brodés', 'coussins_brodes', 'textile', 'coffres', 'rouleaux', '477358', '68b08a', '776290', 'b6e3d0', '756857', 'atelier']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
