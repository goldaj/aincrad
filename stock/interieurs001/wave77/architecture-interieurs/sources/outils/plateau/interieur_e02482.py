"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02482'
SCENE='E02482'
ROW={'origin': 'E02482', 'entrance_id': '102482', 'model': 'Cite5', 'sx': '0.810000008', 'sy': '1.063951612', 'sz': '1.185344845', 'shell_width': '13.478400141', 'shell_depth': '12.137931215', 'ground_storey_height': '3.975987172', 'upper_storey_height': '3.308889512', 'storeys': '3', 'door_width': '1.830600019', 'door_height': '2.917355319', 'door_local_x': '0.000000000', 'threshold_x': '2722.554563904', 'threshold_z': '1847.597709961', 'outward_x': '0.635135020', 'outward_z': '0.772401131'}
PROFILE=['École des croquis de tissus sous lumière', 'École des croquis de tissus sous lumière', 'occupants partagent graphique et formes', 'école_des_croquis_de_tissus_sous_lumière', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:slate:loom']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
