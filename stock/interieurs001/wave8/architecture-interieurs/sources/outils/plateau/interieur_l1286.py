"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l1286'
SCENE='L1286'
ROW={'origin': 'L1286', 'entrance_id': '301286', 'model': 'Logette3', 'sx': '1.501675129', 'sy': '1.037999988', 'sz': '1.538315296', 'shell_width': '14.007625603', 'shell_depth': '9.697539627', 'ground_storey_height': '4.202861950', 'upper_storey_height': '3.436817959', 'storeys': '3', 'door_width': '2.772092288', 'door_height': '2.986325964', 'door_local_x': '0.000000000', 'threshold_x': '3053.682510048', 'threshold_z': '3636.439941501', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Atelier des petites maquettes de chaises', 'Maquettes de chaises', 'artisan de modèles réduits décoratifs', 'mini_chaises', 'maquette', 'coffres', 'formes', '676a42', 'a5b068', '628a90', 'd7e3b6', '75576e', 'atelier']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
