"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l1251'
SCENE='L1251'
ROW={'origin': 'L1251', 'entrance_id': '301251', 'model': 'Logette4', 'sx': '1.599798918', 'sy': '1.030599952', 'sz': '1.473106742', 'shell_width': '14.922924305', 'shell_depth': '9.286464901', 'ground_storey_height': '4.172899205', 'upper_storey_height': '3.412316440', 'storeys': '3', 'door_width': '2.953228802', 'door_height': '2.965036061', 'door_local_x': '0.000000000', 'threshold_x': '3138.000000000', 'threshold_z': '3793.283125029', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des étiquettes à motif', 'Étiquettes à motif', 'artisan d’étiquettes figuratives', 'etiquettes_motif', 'lettres', 'coffres', 'graphique', '615b3c', 'c7c075', '5a8580', 'e1e3b6', '755775', 'atelier']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
