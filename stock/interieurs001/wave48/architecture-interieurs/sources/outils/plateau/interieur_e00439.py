"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00439'
SCENE='E00439'
ROW={'origin': 'E00439', 'entrance_id': '100439', 'model': 'Cite0', 'sx': '1.346666672', 'sy': '1.056915641', 'sz': '0.936206898', 'shell_width': '22.408533423', 'shell_depth': '9.586758638', 'ground_storey_height': '4.046929989', 'upper_storey_height': '3.287007643', 'storeys': '2', 'door_width': '3.043466679', 'door_height': '2.898062687', 'door_local_x': '0.000000000', 'threshold_x': '1892.870449524', 'threshold_z': '1371.042157593', 'outward_x': '-0.554844410', 'outward_z': '-0.831954134'}
PROFILE=['Atelier des reliures de tissu', 'Atelier des reliures de tissu', 'occupants partagent formes et lettres', 'atelier_des_reliures_de_tissu', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:loom:bookrest']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
