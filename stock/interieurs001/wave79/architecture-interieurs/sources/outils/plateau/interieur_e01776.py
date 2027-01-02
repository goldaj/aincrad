"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01776'
SCENE='E01776'
ROW={'origin': 'E01776', 'entrance_id': '101776', 'model': 'Cite11', 'sx': '0.704999998', 'sy': '1.005284190', 'sz': '0.943965510', 'shell_width': '11.731199963', 'shell_depth': '9.666206822', 'ground_storey_height': '3.609975527', 'upper_storey_height': '3.126433831', 'storeys': '3', 'door_width': '1.593299995', 'door_height': '2.756489249', 'door_local_x': '0.000000000', 'threshold_x': '3788.864760590', 'threshold_z': '1700.988646851', 'outward_x': '0.379617630', 'outward_z': '-0.925143478'}
PROFILE=['Bureau des pesées des graines médicinales', 'Bureau des pesées des graines médicinales', 'occupants partagent formes et herbier', 'bureau_des_pesées_des_graines_médicinales', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:scale:herbariumopen']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
