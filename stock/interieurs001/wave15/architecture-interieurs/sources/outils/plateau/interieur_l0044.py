"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9 import construire as build,lancer
CLE='l0044'
SCENE='L0044'
ROW={'origin': 'L0044', 'entrance_id': '300044', 'model': 'Logette1', 'sx': '1.398740104', 'sy': '1.107300043', 'sz': '1.281647161', 'shell_width': '13.047447686', 'shell_depth': '8.079503702', 'ground_storey_height': '4.483457875', 'upper_storey_height': '3.666270443', 'storeys': '2', 'door_width': '2.582074231', 'door_height': '3.185702224', 'door_local_x': '-4.206011491', 'threshold_x': '3458.227366809', 'threshold_z': '4312.161377065', 'outward_x': '-0.270095922', 'outward_z': '-0.962833419'}
PROFILE=['Logette de la récolte modeste', 'Logette de la récolte modeste', 'foyer de jardinier qui trie semences', 'small_harvest', 'herbier', 'effets', 'pots', '6a5546', 'ac9674', '8a815f', 'e3dac6', '554437', 'counter:seedbox:gardenlabel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
