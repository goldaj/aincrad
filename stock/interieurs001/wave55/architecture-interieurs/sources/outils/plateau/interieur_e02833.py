"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02833'
SCENE='E02833'
ROW={'origin': 'E02833', 'entrance_id': '102833', 'model': 'Cite0', 'sx': '0.885000009', 'sy': '1.006124854', 'sz': '1.012068957', 'shell_width': '14.726400148', 'shell_depth': '10.363586120', 'ground_storey_height': '3.852452066', 'upper_storey_height': '3.129048296', 'storeys': '2', 'door_width': '2.000100020', 'door_height': '2.758794350', 'door_local_x': '0.000000000', 'threshold_x': '3663.101045380', 'threshold_z': '1913.799011841', 'outward_x': '-0.445572901', 'outward_z': '0.895245659'}
PROFILE=['Atelier des navettes à bords arrondis', 'Atelier des navettes à bords arrondis', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_bords_arrondis', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:shuttle:tilemodel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
