"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0248'
SCENE='L0248'
ROW={'origin': 'L0248', 'entrance_id': '300248', 'model': 'Logette4', 'sx': '1.284589042', 'sy': '1.046599984', 'sz': '1.288159713', 'shell_width': '11.982646585', 'shell_depth': '8.120558831', 'ground_storey_height': '4.237683336', 'upper_storey_height': '3.465292548', 'storeys': '3', 'door_width': '2.371351372', 'door_height': '3.011068154', 'door_local_x': '0.000000000', 'threshold_x': '2323.802525580', 'threshold_z': '4643.109663275', 'outward_x': '-0.027049356', 'outward_z': '-0.999634099'}
PROFILE=['Logette du tri de quincaillerie', 'Logette du tri de quincaillerie', 'habitant organise fermoirs et attaches', 'house_hardware', 'boites', 'effets', 'formes', '373c52', '6563b0', '71734e', 'b6b7e3', '567351', 'vie']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
