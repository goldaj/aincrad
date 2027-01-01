"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04220'
SCENE='E04220'
ROW={'origin': 'E04220', 'entrance_id': '104220', 'model': 'Cite5', 'sx': '1.225000027', 'sy': '0.999232173', 'sz': '1.127586219', 'shell_width': '20.384000451', 'shell_depth': '11.546482886', 'ground_storey_height': '3.734130630', 'upper_storey_height': '3.107612058', 'storeys': '3', 'door_width': '2.768500061', 'door_height': '2.739894618', 'door_local_x': '0.000000000', 'threshold_x': '3771.572807617', 'threshold_z': '2192.917655640', 'outward_x': '-0.264546379', 'outward_z': '0.964372964'}
PROFILE=['Maison des semenciers de relais', 'Maison des semenciers de relais', 'occupants partagent herbier et carte', 'maison_des_semenciers_de_relais', 'herbier', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:seedbox:routeboard']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
