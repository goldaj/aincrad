"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e00377'
SCENE='E00377'
ROW={'origin': 'E00377', 'entrance_id': '100377', 'model': 'Cite5', 'sx': '0.874999992', 'sy': '1.009588242', 'sz': '1.056034474', 'shell_width': '14.559999860', 'shell_depth': '10.813793010', 'ground_storey_height': '3.772831259', 'upper_storey_height': '3.139819431', 'storeys': '3', 'door_width': '1.977499981', 'door_height': '2.768290958', 'door_local_x': '0.000000000', 'threshold_x': '2498.641009827', 'threshold_z': '1350.725143433', 'outward_x': '0.590183059', 'outward_z': '-0.807269445'}
PROFILE=['Cercle des livres de dessins botaniques', 'Dessins botaniques', 'amateurs de dessins végétaux figuratifs', 'botanique_album', 'herbier', 'tables', 'volumes', '6a5944', 'baa66a', '4f7765', 'ded7af', '705775', 'atelier']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
