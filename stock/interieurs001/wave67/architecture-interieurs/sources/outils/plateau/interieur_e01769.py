"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01769'
SCENE='E01769'
ROW={'origin': 'E01769', 'entrance_id': '101769', 'model': 'Cite8', 'sx': '0.745555535', 'sy': '0.954324603', 'sz': '1.097413786', 'shell_width': '12.406044097', 'shell_depth': '11.237517169', 'ground_storey_height': '3.654108905', 'upper_storey_height': '2.967949516', 'storeys': '2', 'door_width': '1.684955508', 'door_height': '2.616758062', 'door_local_x': '0.000000000', 'threshold_x': '2292.862671509', 'threshold_z': '1710.365285034', 'outward_x': '0.109040374', 'outward_z': '0.994037322'}
PROFILE=['Bureau des pesées des glands', 'Bureau des pesées des glands', 'occupants partagent formes et herbier', 'bureau_des_pesées_des_glands', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:scale:herbbox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
