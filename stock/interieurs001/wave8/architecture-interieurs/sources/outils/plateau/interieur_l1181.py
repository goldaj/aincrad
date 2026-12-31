"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l1181'
SCENE='L1181'
ROW={'origin': 'L1181', 'entrance_id': '301181', 'model': 'Logette0', 'sx': '1.584279299', 'sy': '0.945699990', 'sz': '1.541883707', 'shell_width': '14.778157299', 'shell_depth': '9.720034889', 'ground_storey_height': '3.829139259', 'upper_storey_height': '3.131212666', 'storeys': '3', 'door_width': '2.924579586', 'door_height': '2.720778871', 'door_local_x': '0.000000000', 'threshold_x': '2564.543547009', 'threshold_z': '3933.229982057', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Atelier des tasses avec dessous de bois', 'Dessous de tasses', 'artisan de dessous de table et coupelles', 'dessous_tasses', 'tasses', 'étagères', 'formes', '736147', 'bfa671', '52796c', 'e3dab6', '6e5775', 'atelier']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
