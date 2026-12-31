"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0341'
SCENE='L0341'
ROW={'origin': 'L0341', 'entrance_id': '300341', 'model': 'Logette1', 'sx': '1.224882926', 'sy': '1.077299953', 'sz': '1.304636706', 'shell_width': '11.425707938', 'shell_depth': '8.224429793', 'ground_storey_height': '4.361987508', 'upper_storey_height': '3.566940143', 'storeys': '2', 'door_width': '2.261133882', 'door_height': '3.099391963', 'door_local_x': '-3.683222960', 'threshold_x': '3318.137040414', 'threshold_z': '2518.921478728', 'outward_x': '-0.600419839', 'outward_z': '0.799684949'}
PROFILE=['Logette des broches en étoffe', 'Broches en étoffe', 'artisan de broches et décorations textiles', 'broches_etoffe', 'textile', 'boites', 'formes', '42506c', '6c75b8', '90636f', 'b6bce3', '5d7556', 'atelier']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
