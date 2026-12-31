"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0250'
SCENE='L0250'
ROW={'origin': 'L0250', 'entrance_id': '300250', 'model': 'Logette1', 'sx': '1.246757440', 'sy': '0.962700009', 'sz': '1.325922842', 'shell_width': '11.629753400', 'shell_depth': '8.358617598', 'ground_storey_height': '3.897972338', 'upper_storey_height': '3.187499731', 'storeys': '2', 'door_width': '2.301514234', 'door_height': '2.769687927', 'door_local_x': '-3.748999622', 'threshold_x': '2548.899510440', 'threshold_z': '4369.354836040', 'outward_x': '-0.547125255', 'outward_z': '0.837050748'}
PROFILE=['Atelier des galons de coussin', 'Galons de coussin', 'artisan de passementerie décorative', 'galons_coussin', 'textile', 'rangement', 'rouleaux', '3f633d', '71bf7c', '545479', 'b6e3bb', '755756', 'atelier']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
