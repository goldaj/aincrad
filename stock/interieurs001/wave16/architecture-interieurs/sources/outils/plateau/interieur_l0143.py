"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0143'
SCENE='L0143'
ROW={'origin': 'L0143', 'entrance_id': '300143', 'model': 'Logette0', 'sx': '1.293876557', 'sy': '1.065000057', 'sz': '1.323561479', 'shell_width': '12.069280526', 'shell_depth': '8.343731564', 'ground_storey_height': '4.312185232', 'upper_storey_height': '3.526215189', 'storeys': '3', 'door_width': '2.388496125', 'door_height': '3.064005165', 'door_local_x': '0.000000000', 'threshold_x': '3179.632507765', 'threshold_z': '4589.223489107', 'outward_x': '-0.017278140', 'outward_z': '0.999850722'}
PROFILE=['Foyer du rangement de voyage', 'Foyer du rangement de voyage', 'famille organise étuis et bouteilles', 'travel_organizer', 'sacs', 'effets', 'pots', '574b41', '988776', '9a7567', 'e3dac6', '463b33', 'chestdesk:clasp:bottle']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
