"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0574'
SCENE='L0574'
ROW={'origin': 'L0574', 'entrance_id': '300574', 'model': 'Logette1', 'sx': '1.045527043', 'sy': '1.019600034', 'sz': '1.111451246', 'shell_width': '9.752676256', 'shell_depth': '7.006588655', 'ground_storey_height': '4.128360537', 'upper_storey_height': '3.375895712', 'storeys': '2', 'door_width': '1.930042921', 'door_height': '2.933389297', 'door_local_x': '-3.143899818', 'threshold_x': '3438.116723281', 'threshold_z': '3761.196332267', 'outward_x': '-0.988860460', 'outward_z': '-0.148845524'}
PROFILE=['Logette des carnets familiaux', 'Logette des carnets familiaux', 'couple organise livres et petites lettres', 'carnets_familiaux', 'volumes', 'effets', 'lettres', '574b41', '988776', '8b6656', 'e9dfcf', '463b33', 'shelf:bookrest:memorybox']
INDEX=15
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
