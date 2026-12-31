"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e04681'
SCENE='E04681'
ROW={'origin': 'E04681', 'entrance_id': '104681', 'model': 'Rue0', 'sx': '1.178888888', 'sy': '0.931160748', 'sz': '1.115517285', 'shell_width': '19.616711101', 'shell_depth': '11.422896997', 'ground_storey_height': '3.706019777', 'upper_storey_height': '2.895909926', 'storeys': '2', 'door_width': '2.190375554', 'door_height': '2.485268036', 'door_local_x': '0.000000000', 'threshold_x': '4033.230514832', 'threshold_z': '2258.224659424', 'outward_x': '0.266229115', 'outward_z': '-0.963909777'}
PROFILE=['Atelier des cadrans géométriques', 'Cadrans géométriques', 'artisan qui expose ses tracés et cadrans', 'demonstration', 'boussoles', 'pupitres', 'regles', '674b34', 'c0a376', '486d73', 'e9d7ab', '875c42', 'atelier']
INDEX=18
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
