"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0384'
SCENE='L0384'
ROW={'origin': 'L0384', 'entrance_id': '300384', 'model': 'Logette5', 'sx': '1.251999050', 'sy': '0.987100005', 'sz': '1.227568424', 'shell_width': '11.678647142', 'shell_depth': '7.738591344', 'ground_storey_height': '3.996767921', 'upper_storey_height': '3.268288117', 'storeys': '2', 'door_width': '2.311190247', 'door_height': '2.839886715', 'door_local_x': '3.764761145', 'threshold_x': '3189.183020551', 'threshold_z': '2998.740256449', 'outward_x': '0.382682700', 'outward_z': '0.923879836'}
PROFILE=['Atelier des petits tapis tressés', 'Tapis tressés', 'artisan de tapis et textures ornementales', 'tapis_tresses', 'cordes', 'coffres', 'textile', '61413c', 'b07768', '6a9c74', 'e3c5b6', '605775', 'atelier']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
