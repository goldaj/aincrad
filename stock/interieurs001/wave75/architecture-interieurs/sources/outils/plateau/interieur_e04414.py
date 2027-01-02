"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04414'
SCENE='E04414'
ROW={'origin': 'E04414', 'entrance_id': '104414', 'model': 'Cite1', 'sx': '1.252777789', 'sy': '1.080351353', 'sz': '1.125000001', 'shell_width': '20.846222408', 'shell_depth': '11.520000010', 'ground_storey_height': '4.037273005', 'upper_storey_height': '3.359892707', 'storeys': '3', 'door_width': '2.831277803', 'door_height': '2.962323409', 'door_local_x': '0.000000000', 'threshold_x': '2632.051564026', 'threshold_z': '2216.774269409', 'outward_x': '-0.607375818', 'outward_z': '-0.794414637'}
PROFILE=['Bureau des pesées des peignes de voyage', 'Bureau des pesées des peignes de voyage', 'occupants partagent formes et lettres', 'bureau_des_pesées_des_peignes_de_voyage', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:scale:comb']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
