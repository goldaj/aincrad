"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1187'
SCENE='L1187'
ROW={'origin': 'L1187', 'entrance_id': '301187', 'model': 'Logette1', 'sx': '1.594488263', 'sy': '1.042799950', 'sz': '1.528059006', 'shell_width': '14.873386518', 'shell_depth': '9.632883972', 'ground_storey_height': '4.222296996', 'upper_storey_height': '3.452710633', 'storeys': '2', 'door_width': '2.943425334', 'door_height': '3.000135455', 'door_local_x': '-4.794626207', 'threshold_x': '2574.372610121', 'threshold_z': '4014.146520111', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette du carnet de règles de jeu', 'Logette du carnet de règles de jeu', 'amis rédigent règles de jeux sans pari', 'rules_notebook', 'volumes', 'effets', 'jetons', '6a5546', 'ac9674', '6f728a', 'ded9ca', '554437', 'desk:slate:beadtray']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
