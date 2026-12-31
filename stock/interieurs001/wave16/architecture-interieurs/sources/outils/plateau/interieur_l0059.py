"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0059'
SCENE='L0059'
ROW={'origin': 'L0059', 'entrance_id': '300059', 'model': 'Logette0', 'sx': '1.389296322', 'sy': '1.058200002', 'sz': '1.281861581', 'shell_width': '12.959356089', 'shell_depth': '8.080855404', 'ground_storey_height': '4.284651807', 'upper_storey_height': '3.503700206', 'storeys': '3', 'door_width': '2.564641010', 'door_height': '3.044441405', 'door_local_x': '0.000000000', 'threshold_x': '3356.329485489', 'threshold_z': '3835.177508419', 'outward_x': '0.186866998', 'outward_z': '0.982385222'}
PROFILE=['Foyer du gardien des petites boutiques', 'Foyer du gardien des petites boutiques', 'habitant range les marques et comptes du voisinage', 'small_shop_guard', 'graphique', 'effets', 'lettres', '594739', '9b826b', '8a815f', 'e9dfcf', '44372c', 'chestdesk:slate:memorybox']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
