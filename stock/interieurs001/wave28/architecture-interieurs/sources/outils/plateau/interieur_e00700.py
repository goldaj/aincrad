"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00700'
SCENE='E00700'
ROW={'origin': 'E00700', 'entrance_id': '100700', 'model': 'Cite3', 'sx': '1.067777738', 'sy': '1.133990407', 'sz': '0.921551738', 'shell_width': '17.767821564', 'shell_depth': '9.436689800', 'ground_storey_height': '4.072159552', 'upper_storey_height': '3.526710166', 'storeys': '3', 'door_width': '2.413177688', 'door_height': '3.109401696', 'door_local_x': '0.000000000', 'threshold_x': '3317.181517906', 'threshold_z': '1458.443983154', 'outward_x': '-0.120483368', 'outward_z': '0.992715346'}
PROFILE=['Maison des petits concerts de clochettes', 'Maison des petits concerts de clochettes', 'occupants partagent formes et graphique', 'maison_des_petits_concerts_de_clochettes', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bell:slate']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
