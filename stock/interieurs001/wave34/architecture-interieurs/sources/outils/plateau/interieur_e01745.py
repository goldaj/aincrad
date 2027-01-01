"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01745'
SCENE='E01745'
ROW={'origin': 'E01745', 'entrance_id': '101745', 'model': 'Cite11', 'sx': '0.995555549', 'sy': '1.084437251', 'sz': '1.017241383', 'shell_width': '16.566044327', 'shell_depth': '10.416551762', 'ground_storey_height': '3.894214169', 'upper_storey_height': '3.372599851', 'storeys': '3', 'door_width': '2.249955540', 'door_height': '2.973526942', 'door_local_x': '0.000000000', 'threshold_x': '2157.460479126', 'threshold_z': '1696.304910278', 'outward_x': '0.568418289', 'outward_z': '-0.822739721'}
PROFILE=['Maison des lettres de promenade', 'Maison des lettres de promenade', 'occupants partagent lettres et carte', 'maison_des_lettres_de_promenade', 'lettres', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:writingcase:routeboard']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
