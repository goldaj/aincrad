"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00926'
SCENE='E00926'
ROW={'origin': 'E00926', 'entrance_id': '100926', 'model': 'Cite2', 'sx': '1.063888875', 'sy': '1.004096150', 'sz': '1.212068959', 'shell_width': '17.703110878', 'shell_depth': '12.411586144', 'ground_storey_height': '4.047511582', 'upper_storey_height': '3.122739028', 'storeys': '2', 'door_width': '2.404388857', 'door_height': '2.753231644', 'door_local_x': '0.000000000', 'threshold_x': '4063.996710815', 'threshold_z': '1508.955286255', 'outward_x': '0.505431496', 'outward_z': '-0.862866735'}
PROFILE=['Cercle des maquettes de petits ponts', 'Cercle des maquettes de petits ponts', 'apprentis conçoivent de simples structures civiles', 'maquettes_petits_ponts', 'maquette', 'effets', 'plans', '735741', 'b18b5f', '6f728a', 'e5dcc9', '59422f', 'steppedbench:modelarch:bridge']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
