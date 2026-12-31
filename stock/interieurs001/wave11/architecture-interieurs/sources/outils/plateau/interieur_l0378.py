"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0378'
SCENE='L0378'
ROW={'origin': 'L0378', 'entrance_id': '300378', 'model': 'Logette2', 'sx': '1.223633187', 'sy': '1.085500002', 'sz': '1.268574870', 'shell_width': '11.414050368', 'shell_depth': '7.997095983', 'ground_storey_height': '4.395189508', 'upper_storey_height': '3.594090506', 'storeys': '3', 'door_width': '2.258826863', 'door_height': '3.122983505', 'door_local_x': '3.679464993', 'threshold_x': '3442.270630468', 'threshold_z': '2601.294044403', 'outward_x': '-0.612079065', 'outward_z': '0.790796572'}
PROFILE=['Logette des jeux de couleurs', 'Logette des jeux de couleurs', 'famille qui trie perles de jeu sans pari', 'color_games', 'jetons', 'réserve', 'formes', '5d5c3c', '91a35b', '48526b', 'd8e3ac', '755475', 'vie']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
