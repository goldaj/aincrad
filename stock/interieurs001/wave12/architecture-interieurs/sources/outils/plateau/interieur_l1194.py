"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l1194'
SCENE='L1194'
ROW={'origin': 'L1194', 'entrance_id': '301194', 'model': 'Logette4', 'sx': '1.581045628', 'sy': '1.009999990', 'sz': '1.536164045', 'shell_width': '14.747993614', 'shell_depth': '9.683978142', 'ground_storey_height': '4.089489961', 'upper_storey_height': '3.344109968', 'storeys': '3', 'door_width': '2.918610229', 'door_height': '2.905769973', 'door_local_x': '0.000000000', 'threshold_x': '2594.387207031', 'threshold_z': '3648.892037899', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette de la table des jeux', 'Logette de la table des jeux', 'amis des jeux de société sans pari', 'friends_table', 'tablier', 'réserve', 'jetons', '496641', '67b56b', '7e537c', 'ade0af', '75545e', 'vie']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
