"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01148'
SCENE='E01148'
ROW={'origin': 'E01148', 'entrance_id': '101148', 'model': 'Cite0', 'sx': '1.200555516', 'sy': '1.021674514', 'sz': '1.239655183', 'shell_width': '19.977243791', 'shell_depth': '12.694069078', 'ground_storey_height': '3.911991713', 'upper_storey_height': '3.177407738', 'storeys': '2', 'door_width': '2.713255467', 'door_height': '2.801431517', 'door_local_x': '0.000000000', 'threshold_x': '1563.709403992', 'threshold_z': '1566.341733704', 'outward_x': '-0.601954399', 'outward_z': '-0.798530464'}
PROFILE=['Foyer des fabricants de housses de vases', 'Foyer des fabricants de housses de vases', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_vases', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:sewingbox:measure']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
