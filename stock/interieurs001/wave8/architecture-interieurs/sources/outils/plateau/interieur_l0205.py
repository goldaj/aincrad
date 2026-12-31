"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0205'
SCENE='L0205'
ROW={'origin': 'L0205', 'entrance_id': '300205', 'model': 'Logette2', 'sx': '1.271993011', 'sy': '1.094200015', 'sz': '1.319978165', 'shell_width': '11.865150802', 'shell_depth': '8.321142352', 'ground_storey_height': '4.430415861', 'upper_storey_height': '3.622896250', 'storeys': '3', 'door_width': '2.348099097', 'door_height': '3.148013443', 'door_local_x': '3.824882983', 'threshold_x': '2422.794709861', 'threshold_z': '3973.835350480', 'outward_x': '-0.923879695', 'outward_z': '-0.382683041'}
PROFILE=['Logette des rubans de panier', 'Rubans de panier', 'artisan de liens pour paniers', 'ruban_panier', 'cordes', 'étagères', 'sacs', '557347', '7eb86c', '4b536e', 'bbe3b6', '75575b', 'atelier']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
