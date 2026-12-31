"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0198'
SCENE='L0198'
ROW={'origin': 'L0198', 'entrance_id': '300198', 'model': 'Logette4', 'sx': '1.373791817', 'sy': '1.063099980', 'sz': '1.223494232', 'shell_width': '12.814730072', 'shell_depth': '7.712907637', 'ground_storey_height': '4.304491820', 'upper_storey_height': '3.519924035', 'storeys': '3', 'door_width': '2.536019695', 'door_height': '3.058538643', 'door_local_x': '0.000000000', 'threshold_x': '3343.204988720', 'threshold_z': '4337.046171975', 'outward_x': '0.923879579', 'outward_z': '-0.382683319'}
PROFILE=['Logette des paniers de repas', 'Paniers de repas', 'artisan de paniers et services de table', 'paniers_repas', 'fruits', 'étagères', 'tasses', '5c633d', 'a6c775', '638490', 'd2e3b6', '75566c', 'atelier']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
