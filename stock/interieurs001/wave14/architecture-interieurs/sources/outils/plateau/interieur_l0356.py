"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0356'
SCENE='L0356'
ROW={'origin': 'L0356', 'entrance_id': '300356', 'model': 'Logette0', 'sx': '1.243596905', 'sy': '1.048200011', 'sz': '1.276689622', 'shell_width': '11.600271929', 'shell_depth': '8.048251376', 'ground_storey_height': '4.244161846', 'upper_storey_height': '3.470590237', 'storeys': '3', 'door_width': '2.295679886', 'door_height': '3.015671432', 'door_local_x': '0.000000000', 'threshold_x': '2516.386276402', 'threshold_z': '2471.998483398', 'outward_x': '0.792715614', 'outward_z': '0.609591630'}
PROFILE=['Logette des rangements à paniers', 'Logette des rangements à paniers', 'petit foyer qui trie accessoires de marché', 'basket_routine', 'cordes', 'effets', 'formes', '533e5b', 'ab63b0', '71a16d', 'ddb6e3', '51736b', 'vie']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
