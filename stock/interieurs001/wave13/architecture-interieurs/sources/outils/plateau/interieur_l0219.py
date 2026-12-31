"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0219'
SCENE='L0219'
ROW={'origin': 'L0219', 'entrance_id': '300219', 'model': 'Logette0', 'sx': '1.320902949', 'sy': '1.070099950', 'sz': '1.265761263', 'shell_width': '12.321382709', 'shell_depth': '7.979359000', 'ground_storey_height': '4.332834697', 'upper_storey_height': '3.543100934', 'storeys': '3', 'door_width': '2.438386844', 'door_height': '3.078677556', 'door_local_x': '0.000000000', 'threshold_x': '3518.400775976', 'threshold_z': '3069.144865585', 'outward_x': '0.294373931', 'outward_z': '-0.955690320'}
PROFILE=['Foyer de la petite collection de vases', 'Foyer de la petite collection de vases', 'famille conserve ses petits récipients', 'vase_family', 'pots', 'effets', 'souvenirs', '4f323b', 'b26872', '5e9082', 'e8bcbc', '565a75', 'vie']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
