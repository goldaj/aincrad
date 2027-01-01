"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02705'
SCENE='E02705'
ROW={'origin': 'E02705', 'entrance_id': '102705', 'model': 'Cite11', 'sx': '1.173333357', 'sy': '1.076730251', 'sz': '1.158620663', 'shell_width': '19.524267057', 'shell_depth': '11.864275586', 'ground_storey_height': '3.866538332', 'upper_storey_height': '3.348631082', 'storeys': '3', 'door_width': '2.651733386', 'door_height': '2.952394349', 'door_local_x': '0.000000000', 'threshold_x': '3570.971748810', 'threshold_z': '1878.309453125', 'outward_x': '-0.175023050', 'outward_z': '-0.984564336'}
PROFILE=['Atelier des navettes à bords sculptés', 'Atelier des navettes à bords sculptés', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_bords_sculptés', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:shuttle:tilemodel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
