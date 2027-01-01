"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01591'
SCENE='E01591'
ROW={'origin': 'E01591', 'entrance_id': '101591', 'model': 'Cite5', 'sx': '1.045000054', 'sy': '0.974346340', 'sz': '1.206034511', 'shell_width': '17.388800897', 'shell_depth': '12.349793395', 'ground_storey_height': '3.641132271', 'upper_storey_height': '3.030217116', 'storeys': '3', 'door_width': '2.361700122', 'door_height': '2.671657663', 'door_local_x': '0.000000000', 'threshold_x': '2498.478986320', 'threshold_z': '1679.328623047', 'outward_x': '0.045188632', 'outward_z': '0.998978472'}
PROFILE=['Bureau des pesées des perles', 'Bureau des pesées des perles', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_perles', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:scale:tilemodel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
