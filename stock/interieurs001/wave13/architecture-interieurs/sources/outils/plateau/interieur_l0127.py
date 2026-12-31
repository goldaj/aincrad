"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0127'
SCENE='L0127'
ROW={'origin': 'L0127', 'entrance_id': '300127', 'model': 'Logette1', 'sx': '1.355803190', 'sy': '1.021199942', 'sz': '1.268975881', 'shell_width': '12.646932161', 'shell_depth': '7.999623951', 'ground_storey_height': '4.134838564', 'upper_storey_height': '3.381193007', 'storeys': '2', 'door_width': '2.502812690', 'door_height': '2.937992232', 'door_local_x': '-4.076900194', 'threshold_x': '3375.162901833', 'threshold_z': '4303.554550756', 'outward_x': '-0.382683955', 'outward_z': '-0.923879316'}
PROFILE=['Foyer de la mère et du jeune copiste', 'Foyer de la mère et du jeune copiste', 'famille pratique la copie de texte', 'family_copy', 'volumes', 'effets', 'plumes', '32344f', '655fa3', '858256', 'c7bce8', '567558', 'vie']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
