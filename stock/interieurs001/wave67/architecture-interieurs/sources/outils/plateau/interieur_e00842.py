"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00842'
SCENE='E00842'
ROW={'origin': 'E00842', 'entrance_id': '100842', 'model': 'Cite0', 'sx': '1.042222210', 'sy': '0.967931151', 'sz': '1.113793075', 'shell_width': '17.342577574', 'shell_depth': '11.405241085', 'ground_storey_height': '3.706208379', 'upper_storey_height': '3.010265881', 'storeys': '2', 'door_width': '2.355422194', 'door_height': '2.654067217', 'door_local_x': '0.000000000', 'threshold_x': '1975.299339294', 'threshold_z': '1488.103134460', 'outward_x': '0.494397067', 'outward_z': '-0.869236182'}
PROFILE=['Foyer des fabricants de coffrets de voyage de jour', 'Foyer des fabricants de coffrets de voyage de jour', 'occupants partagent formes et carte', 'foyer_des_fabricants_de_coffrets_de_voyage_de_jour', 'formes', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:memorybox:bridge']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
