"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0369'
SCENE='L0369'
ROW={'origin': 'L0369', 'entrance_id': '300369', 'model': 'Logette1', 'sx': '1.235708318', 'sy': '1.084699988', 'sz': '1.271916612', 'shell_width': '11.526687189', 'shell_depth': '8.018162321', 'ground_storey_height': '4.391950253', 'upper_storey_height': '3.591441661', 'storeys': '2', 'door_width': '2.281117555', 'door_height': '3.120681867', 'door_local_x': '-3.715774912', 'threshold_x': '2985.403265017', 'threshold_z': '4182.811242156', 'outward_x': '0.076718884', 'outward_z': '-0.997052763'}
PROFILE=['Logette des étiquettes de pots', 'Étiquettes de pots', 'artisan d’étiquettes figuratives de poterie', 'etiquettes_pots', 'lettres', 'boites', 'pots', '664875', 'ae6cb8', '857a5b', 'dcb6e3', '56756e', 'atelier']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
