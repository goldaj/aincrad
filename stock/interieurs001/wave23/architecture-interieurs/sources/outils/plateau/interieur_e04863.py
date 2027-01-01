"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04863'
SCENE='E04863'
ROW={'origin': 'E04863', 'entrance_id': '104863', 'model': 'Cite4', 'sx': '0.884444464', 'sy': '1.080343962', 'sz': '0.847413795', 'shell_width': '14.717155886', 'shell_depth': '8.677517260', 'ground_storey_height': '4.136637029', 'upper_storey_height': '3.359869721', 'storeys': '2', 'door_width': '1.998844489', 'door_height': '2.962303143', 'door_local_x': '0.000000000', 'threshold_x': '1506.480480652', 'threshold_z': '2297.020448914', 'outward_x': '-0.403225873', 'outward_z': '0.915100484'}
PROFILE=['Atelier des carnets de journée', 'Atelier des carnets de journée', 'habitants classent lettres et notes quotidiennes', 'carnets_journee', 'lettres', 'effets', 'volumes', '735741', 'b18b5f', '9a7567', 'e9dfcf', '59422f', 'chestdesk:writingcase:ledgeropen']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
