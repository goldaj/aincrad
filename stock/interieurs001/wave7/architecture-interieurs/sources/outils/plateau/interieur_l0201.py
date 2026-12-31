"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0201'
SCENE='L0201'
ROW={'origin': 'L0201', 'entrance_id': '300201', 'model': 'Logette2', 'sx': '1.262304099', 'sy': '1.099499941', 'sz': '1.330850685', 'shell_width': '11.774772634', 'shell_depth': '8.389682721', 'ground_storey_height': '4.451875261', 'upper_storey_height': '3.640444304', 'storeys': '3', 'door_width': '2.330213366', 'door_height': '3.163261330', 'door_local_x': '3.795748425', 'threshold_x': '2763.829796103', 'threshold_z': '4412.266856717', 'outward_x': '0.683018517', 'outward_z': '-0.730401058'}
PROFILE=['Atelier des marque-pages de voyage', 'Marque-pages', 'artisan de rubans pour livres et carnets', 'marque_pages', 'volumes', 'coffres', 'textile', '5a6c42', '81b068', '6b839c', 'c7e3b6', '755664', 'atelier']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
