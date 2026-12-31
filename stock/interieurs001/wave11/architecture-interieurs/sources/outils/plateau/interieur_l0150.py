"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0150'
SCENE='L0150'
ROW={'origin': 'L0150', 'entrance_id': '300150', 'model': 'Logette0', 'sx': '1.340477566', 'sy': '1.097700000', 'sz': '1.272794586', 'shell_width': '12.503974740', 'shell_depth': '8.023697069', 'ground_storey_height': '4.444587299', 'upper_storey_height': '3.634484699', 'storeys': '3', 'door_width': '2.474521588', 'door_height': '3.158082899', 'door_local_x': '0.000000000', 'threshold_x': '2197.126267088', 'threshold_z': '2533.244869465', 'outward_x': '-0.935936733', 'outward_z': '-0.352168188'}
PROFILE=['Logette des souvenirs tintants', 'Logette des souvenirs tintants', 'collectionneur de clochettes décoratives', 'bell_collect', 'souvenirs', 'réserve', 'formes', '416653', '579c8c', '8e5f83', 'ace3d3', '756554', 'vie']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
