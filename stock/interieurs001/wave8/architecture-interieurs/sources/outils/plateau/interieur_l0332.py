"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0332'
SCENE='L0332'
ROW={'origin': 'L0332', 'entrance_id': '300332', 'model': 'Logette5', 'sx': '1.265336985', 'sy': '1.088899970', 'sz': '1.265337154', 'shell_width': '11.803063396', 'shell_depth': '7.976685416', 'ground_storey_height': '4.408955979', 'upper_storey_height': '3.605347801', 'storeys': '2', 'door_width': '2.335812074', 'door_height': '3.132765214', 'door_local_x': '3.804868314', 'threshold_x': '3432.309424590', 'threshold_z': '3615.235461415', 'outward_x': '0.707106923', 'outward_z': '-0.707106640'}
PROFILE=['Atelier des brosses décoratives de table', 'Brosses de table', 'artisan de petites brosses domestiques', 'brosses_table', 'formes', 'réserve', 'cordes', '4c426a', '8168b0', '795f52', 'cbb6e3', '577564', 'atelier']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
