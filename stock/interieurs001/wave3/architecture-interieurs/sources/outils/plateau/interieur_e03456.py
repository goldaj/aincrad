"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e03456'
SCENE='E03456'
ROW={'origin': 'E03456', 'entrance_id': '103456', 'model': 'Rue4', 'sx': '0.742777804', 'sy': '0.990841985', 'sz': '0.885344821', 'shell_width': '12.359822665', 'shell_depth': '9.065930965', 'ground_storey_height': '3.918780050', 'upper_storey_height': '3.081518573', 'storeys': '2', 'door_width': '1.380081161', 'door_height': '2.644557257', 'door_local_x': '0.000000000', 'threshold_x': '4362.528865356', 'threshold_z': '2029.439116516', 'outward_x': '0.335122705', 'outward_z': '-0.942174491'}
PROFILE=['Librairie des cahiers à dessins', 'Cahiers à dessins', 'libraire de cahiers et albums figuratifs', 'cahiers_comptoir', 'volumes', 'réserve', 'graphique', '665141', 'bd9b77', '785f83', 'e1d0b1', '676f5c', 'axes']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
