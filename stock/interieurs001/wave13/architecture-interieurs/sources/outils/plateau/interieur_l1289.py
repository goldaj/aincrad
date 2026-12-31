"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l1289'
SCENE='L1289'
ROW={'origin': 'L1289', 'entrance_id': '301289', 'model': 'Logette5', 'sx': '1.497852087', 'sy': '1.050799966', 'sz': '1.535188556', 'shell_width': '13.971964268', 'shell_depth': '9.677828655', 'ground_storey_height': '4.254689062', 'upper_storey_height': '3.479198687', 'storeys': '2', 'door_width': '2.765034953', 'door_height': '3.023151502', 'door_local_x': '4.504041226', 'threshold_x': '3114.973255372', 'threshold_z': '3753.361035284', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer des souvenirs du marché', 'Foyer des souvenirs du marché', 'couple conserve objets de marché', 'market_memories', 'souvenirs', 'effets', 'pots', '3d613e', '68b278', '794f76', 'bce8cc', '755c56', 'vie']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
