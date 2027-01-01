"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02221'
SCENE='E02221'
ROW={'origin': 'E02221', 'entrance_id': '102221', 'model': 'Cite5', 'sx': '1.305555517', 'sy': '0.997660637', 'sz': '0.825862066', 'shell_width': '21.724443801', 'shell_depth': '8.456827560', 'ground_storey_height': '3.728257800', 'upper_storey_height': '3.102724581', 'storeys': '3', 'door_width': '2.950555468', 'door_height': '2.735585466', 'door_local_x': '0.000000000', 'threshold_x': '1588.460499878', 'threshold_z': '1791.847021484', 'outward_x': '-0.527252456', 'outward_z': '-0.849708684'}
PROFILE=['Maison des tissus de promenade', 'Maison des tissus de promenade', 'occupants partagent textile et carte', 'maison_des_tissus_de_promenade', 'textile', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:weavepanel:routeboard']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
