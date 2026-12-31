"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0154'
SCENE='L0154'
ROW={'origin': 'L0154', 'entrance_id': '300154', 'model': 'Logette5', 'sx': '1.393758095', 'sy': '0.967700005', 'sz': '1.222963850', 'shell_width': '13.000975512', 'shell_depth': '7.709564111', 'ground_storey_height': '3.918217319', 'upper_storey_height': '3.204054715', 'storeys': '2', 'door_width': '2.572877444', 'door_height': '2.784072913', 'door_local_x': '4.191030592', 'threshold_x': '2385.279571371', 'threshold_z': '3375.833700467', 'outward_x': '0.707106909', 'outward_z': '-0.707106653'}
PROFILE=['Foyer du jeu de tri', 'Foyer du jeu de tri', 'famille jouant au tri de jetons', 'sorting_game', 'jetons', 'réserve', 'pions', '3f3c5d', '8063ad', '829562', 'c1ade0', '547556', 'vie']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
