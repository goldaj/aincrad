"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03706'
SCENE='E03706'
ROW={'origin': 'E03706', 'entrance_id': '103706', 'model': 'Cite11', 'sx': '0.798888915', 'sy': '1.072409391', 'sz': '1.025862092', 'shell_width': '13.293511551', 'shell_depth': '10.504827825', 'ground_storey_height': '3.851022125', 'upper_storey_height': '3.335193207', 'storeys': '3', 'door_width': '1.805488949', 'door_height': '2.940546551', 'door_local_x': '0.000000000', 'threshold_x': '4514.072956085', 'threshold_z': '2098.127389221', 'outward_x': '-0.319290113', 'outward_z': '0.947657018'}
PROFILE=['Cabinet des flacons et reliefs de coffrets', 'Cabinet des flacons et reliefs de coffrets', 'occupants partagent formes et graphique', 'cabinet_des_flacons_et_reliefs_de_coffrets', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:bottle:moulding']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
