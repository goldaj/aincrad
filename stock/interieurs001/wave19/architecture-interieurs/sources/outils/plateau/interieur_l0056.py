"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0056'
SCENE='L0056'
ROW={'origin': 'L0056', 'entrance_id': '300056', 'model': 'Logette3', 'sx': '1.356356031', 'sy': '1.020400047', 'sz': '1.315298847', 'shell_width': '12.652089057', 'shell_depth': '8.291643930', 'ground_storey_height': '4.131599792', 'upper_storey_height': '3.378544557', 'storeys': '3', 'door_width': '2.503833233', 'door_height': '2.935690936', 'door_local_x': '0.000000000', 'threshold_x': '2929.560965872', 'threshold_z': '4508.345412812', 'outward_x': '-0.999882048', 'outward_z': '0.015358723'}
PROFILE=['Foyer des cartons à dessins', 'Foyer des cartons à dessins', 'famille classe croquis et feuilles de travail', 'foyer_cartons_dessins', 'graphique', 'effets', 'lettres', '574b41', '988776', '6c8390', 'e9dfcf', '463b33', 'desk:slate:pigmenttray']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
