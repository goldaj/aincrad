"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0009'
SCENE='L0009'
ROW={'origin': 'L0009', 'entrance_id': '300009', 'model': 'Logette3', 'sx': '1.391575327', 'sy': '1.075299978', 'sz': '1.323615953', 'shell_width': '12.980614652', 'shell_depth': '8.344074969', 'ground_storey_height': '4.353889612', 'upper_storey_height': '3.560318228', 'storeys': '3', 'door_width': '2.568848054', 'door_height': '3.093638037', 'door_local_x': '0.000000000', 'threshold_x': '3474.671840453', 'threshold_z': '3737.958251251', 'outward_x': '0.116150582', 'outward_z': '-0.993231616'}
PROFILE=['Logette du change de vêtements', 'Logette du change de vêtements', 'habitant range et prépare effets de sortie', 'clothes_change', 'textile', 'effets', 'boites', '5b513e', 'a1995a', '565a7e', 'e3dbb6', '6a5173', 'vie']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
