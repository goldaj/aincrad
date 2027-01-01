"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00941'
SCENE='E00941'
ROW={'origin': 'E00941', 'entrance_id': '100941', 'model': 'Cite5', 'sx': '0.817777787', 'sy': '1.094169140', 'sz': '1.010344818', 'shell_width': '13.607822379', 'shell_depth': '10.345930939', 'ground_storey_height': '4.088910076', 'upper_storey_height': '3.402866025', 'storeys': '3', 'door_width': '1.848177799', 'door_height': '3.000211782', 'door_local_x': '0.000000000', 'threshold_x': '1521.064291687', 'threshold_z': '1516.026988525', 'outward_x': '-0.546248150', 'outward_z': '-0.837623399'}
PROFILE=['Foyer des fabricants de housses de coussins', 'Foyer des fabricants de housses de coussins', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_coussins', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:sewingbox:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
