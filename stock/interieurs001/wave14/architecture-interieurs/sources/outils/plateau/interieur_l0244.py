"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0244'
SCENE='L0244'
ROW={'origin': 'L0244', 'entrance_id': '300244', 'model': 'Logette2', 'sx': '1.297815095', 'sy': '1.080500007', 'sz': '1.275571299', 'shell_width': '12.106019209', 'shell_depth': '8.041201468', 'ground_storey_height': '4.374944527', 'upper_storey_height': '3.577535522', 'storeys': '3', 'door_width': '2.395766666', 'door_height': '3.108598519', 'door_local_x': '3.902529992', 'threshold_x': '3215.972786003', 'threshold_z': '2469.351837819', 'outward_x': '-0.648518594', 'outward_z': '0.761198813'}
PROFILE=['Foyer des amis du petit théâtre', 'Foyer des amis du petit théâtre', 'amis préparent accessoires décoratifs', 'theater_friends', 'formes', 'effets', 'manuscrit', '445063', '5e6ca8', 'a1976d', 'b6c1e3', '5d7351', 'vie']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
