"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0165'
SCENE='L0165'
ROW={'origin': 'L0165', 'entrance_id': '300165', 'model': 'Logette1', 'sx': '1.324281358', 'sy': '0.970099986', 'sz': '1.282215143', 'shell_width': '12.352896510', 'shell_depth': '8.083084261', 'ground_storey_height': '3.927934842', 'upper_storey_height': '3.212001052', 'storeys': '2', 'door_width': '2.444623387', 'door_height': '2.790977659', 'door_local_x': '-3.982114044', 'threshold_x': '2443.330024437', 'threshold_z': '3396.039361996', 'outward_x': '-0.137444539', 'outward_z': '0.990509464'}
PROFILE=['Foyer des petits travaux verts', 'Foyer des petits travaux verts', 'habitant qui entretient les jardinières', 'green_care', 'herbier', 'réserve', 'pots', '36544c', '5ba1a3', '996780', 'ace3e2', '756d54', 'vie']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
