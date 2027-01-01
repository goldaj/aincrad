"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03116'
SCENE='E03116'
ROW={'origin': 'E03116', 'entrance_id': '103116', 'model': 'Cite10', 'sx': '1.435000009', 'sy': '1.033659458', 'sz': '1.116379341', 'shell_width': '23.878400147', 'shell_depth': '11.431724453', 'ground_storey_height': '4.166681276', 'upper_storey_height': '3.214680915', 'storeys': '2', 'door_width': '3.243100020', 'door_height': '2.834294234', 'door_local_x': '0.000000000', 'threshold_x': '1955.550406494', 'threshold_z': '1959.879007874', 'outward_x': '0.691134709', 'outward_z': '-0.722725960'}
PROFILE=['Atelier des fanions de passage', 'Atelier des fanions de passage', 'occupants partagent formes et carte', 'atelier_des_fanions_de_passage', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:shuttle:routeboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
