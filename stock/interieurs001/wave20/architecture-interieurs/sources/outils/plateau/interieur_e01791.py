"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e01791'
SCENE='E01791'
ROW={'origin': 'E01791', 'entrance_id': '101791', 'model': 'Cite4', 'sx': '1.223333291', 'sy': '0.982035697', 'sz': '0.996551733', 'shell_width': '20.356265968', 'shell_depth': '10.204689749', 'ground_storey_height': '3.760214682', 'upper_storey_height': '3.054131016', 'storeys': '2', 'door_width': '2.764733238', 'door_height': '2.692741880', 'door_local_x': '0.000000000', 'threshold_x': '3104.968698120', 'threshold_z': '1704.748669434', 'outward_x': '0.534794882', 'outward_z': '-0.844981914'}
PROFILE=['Maison des collations de guilde', 'Maison des collations de guilde', 'compagnons de guilde tiennent petites collations', 'collations_guilde', 'pain', 'effets', 'tasses', '574b41', '988776', '627e78', 'e5dcc9', '463b33', 'chestdesk:breadboard:bottle']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
