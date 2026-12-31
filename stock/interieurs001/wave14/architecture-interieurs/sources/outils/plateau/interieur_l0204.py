"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0204'
SCENE='L0204'
ROW={'origin': 'L0204', 'entrance_id': '300204', 'model': 'Logette3', 'sx': '1.305241341', 'sy': '0.992500007', 'sz': '1.286371718', 'shell_width': '12.175291233', 'shell_depth': '8.109287309', 'ground_storey_height': '4.018632529', 'upper_storey_height': '3.286167524', 'storeys': '3', 'door_width': '2.409475516', 'door_height': '2.855422521', 'door_local_x': '0.000000000', 'threshold_x': '2757.230016225', 'threshold_z': '3383.502011189', 'outward_x': '0.465151158', 'outward_z': '-0.885231270'}
PROFILE=['Logette du cahier de cuisine familial', 'Logette du cahier de cuisine familial', 'famille note et organise ses recettes', 'family_recipebook', 'recettes', 'effets', 'pain', '3e4f5b', '5a77a1', '958165', 'b6cbe3', '657351', 'vie']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
