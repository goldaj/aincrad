"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0189'
SCENE='L0189'
ROW={'origin': 'L0189', 'entrance_id': '300189', 'model': 'Logette4', 'sx': '1.352399249', 'sy': '0.936399996', 'sz': '1.245760000', 'shell_width': '12.615180199', 'shell_depth': '7.853271041', 'ground_storey_height': '3.791483585', 'upper_storey_height': '3.100420388', 'storeys': '3', 'door_width': '2.496529014', 'door_height': '2.694022789', 'door_local_x': '0.000000000', 'threshold_x': '2297.394322111', 'threshold_z': '2454.715531368', 'outward_x': '0.553681974', 'outward_z': '-0.832728210'}
PROFILE=['Logette : Navettes à fil', 'Navettes à fil', 'artisan voisin spécialisé en navettes à fil', 'shuttle', 'cordes', 'réserve', 'textile', '606f4a', '8ba667', '6a6da1', 'cde3b6', '75546b', 'atelier']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
