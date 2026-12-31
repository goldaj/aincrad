"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0391'
SCENE='L0391'
ROW={'origin': 'L0391', 'entrance_id': '300391', 'model': 'Logette4', 'sx': '1.233937005', 'sy': '1.044399977', 'sz': '1.238137425', 'shell_width': '11.510164379', 'shell_depth': '7.805218325', 'ground_storey_height': '4.228775506', 'upper_storey_height': '3.458008323', 'storeys': '3', 'door_width': '2.277847711', 'door_height': '3.004738733', 'door_local_x': '0.000000000', 'threshold_x': '2539.809729817', 'threshold_z': '3585.660618382', 'outward_x': '-0.431298670', 'outward_z': '0.902209209'}
PROFILE=['Logette des liens de table', 'Logette des liens de table', 'artisan des liens de rangement', 'table_ties', 'cordes', 'effets', 'tasses', '63503c', 'a48764', '6c8390', 'e8e0d2', '504033', 'chestdesk:rings:braidframe']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
