"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l1243'
SCENE='L1243'
ROW={'origin': 'L1243', 'entrance_id': '301243', 'model': 'Logette1', 'sx': '1.546936989', 'sy': '1.052800059', 'sz': '1.529189944', 'shell_width': '14.429828232', 'shell_depth': '9.640013409', 'ground_storey_height': '4.262787440', 'upper_storey_height': '3.485820996', 'storeys': '2', 'door_width': '2.855645681', 'door_height': '3.028905771', 'door_local_x': '-4.651639525', 'threshold_x': '3066.303526932', 'threshold_z': '2824.088352284', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer du carnet des couleurs', 'Foyer du carnet des couleurs', 'famille garde dessins d’ornement', 'color_journal', 'graphique', 'effets', 'lettres', '574b41', '988776', '6d795e', 'e8e0d2', '463b33', 'desk:pigmenttray:slate']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
