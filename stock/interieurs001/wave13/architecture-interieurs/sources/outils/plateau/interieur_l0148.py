"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0148'
SCENE='L0148'
ROW={'origin': 'L0148', 'entrance_id': '300148', 'model': 'Logette1', 'sx': '1.351807363', 'sy': '1.062399983', 'sz': '1.262886614', 'shell_width': '12.609659079', 'shell_depth': '7.961237212', 'ground_storey_height': '4.301657533', 'upper_storey_height': '3.517606345', 'storeys': '2', 'door_width': '2.495436391', 'door_height': '3.056524752', 'door_local_x': '-4.064884740', 'threshold_x': '3473.093775037', 'threshold_z': '4532.288810654', 'outward_x': '-0.198341643', 'outward_z': '-0.980132946'}
PROFILE=['Logette du lanternier au repos', 'Logette du lanternier au repos', 'habitant range petits luminaires de table', 'lamp_rest', 'lanternes', 'effets', 'formes', '49324f', 'b96cba', '4e6e47', 'e8bce2', '567574', 'vie']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
