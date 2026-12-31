"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1268'
SCENE='L1268'
ROW={'origin': 'L1268', 'entrance_id': '301268', 'model': 'Logette5', 'sx': '1.548595190', 'sy': '0.973800004', 'sz': '1.507593274', 'shell_width': '14.445295933', 'shell_depth': '9.503868000', 'ground_storey_height': '3.942916214', 'upper_storey_height': '3.224251812', 'storeys': '2', 'door_width': '2.858706721', 'door_height': '2.801622610', 'door_local_x': '4.656625736', 'threshold_x': '2680.695537607', 'threshold_z': '3677.443472013', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette des cadres de récit', 'Logette des cadres de récit', 'dessinateur prépare petits panneaux', 'story_frames', 'graphique', 'effets', 'lettres', '63503c', 'a48764', '6c8390', 'e8e0d2', '504033', 'pairedplinth:slate:bookrest']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
