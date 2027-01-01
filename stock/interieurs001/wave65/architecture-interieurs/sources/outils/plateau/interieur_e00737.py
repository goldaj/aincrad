"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00737'
SCENE='E00737'
ROW={'origin': 'E00737', 'entrance_id': '100737', 'model': 'Cite4', 'sx': '0.844444427', 'sy': '0.992185891', 'sz': '0.918965508', 'shell_width': '14.051555270', 'shell_depth': '9.410206802', 'ground_storey_height': '3.799079775', 'upper_storey_height': '3.085698120', 'storeys': '2', 'door_width': '1.908444406', 'door_height': '2.720573712', 'door_local_x': '0.000000000', 'threshold_x': '4017.758457336', 'threshold_z': '1469.619752502', 'outward_x': '-0.450877545', 'outward_z': '0.892585816'}
PROFILE=['Foyer des fabricants de housses de bougies de voyage', 'Foyer des fabricants de housses de bougies de voyage', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_bougies_de_voyage', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:sewingbox:loom']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
