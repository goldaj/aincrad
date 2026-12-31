"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0330'
SCENE='L0330'
ROW={'origin': 'L0330', 'entrance_id': '300330', 'model': 'Logette5', 'sx': '1.227343629', 'sy': '1.086899996', 'sz': '1.305506864', 'shell_width': '11.448661374', 'shell_depth': '8.229915268', 'ground_storey_height': '4.400858083', 'upper_storey_height': '3.598725886', 'storeys': '2', 'door_width': '2.265676340', 'door_height': '3.127011288', 'door_local_x': '3.690622293', 'threshold_x': '2268.574434941', 'threshold_z': '2872.903474778', 'outward_x': '-0.916083200', 'outward_z': '-0.400988244'}
PROFILE=['Logette des étuis de boussole', 'Étuis de boussole', 'artisan d’étuis d’instruments décoratifs', 'etuis_boussole', 'boussoles', 'réserve', 'etuis', '486d75', '75a7c7', '795470', 'b6d3e3', '6c7556', 'atelier']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
