"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9 import construire as build,lancer
CLE='l0235'
SCENE='L0235'
ROW={'origin': 'L0235', 'entrance_id': '300235', 'model': 'Logette2', 'sx': '1.299516173', 'sy': '1.020300031', 'sz': '1.276113904', 'shell_width': '12.121886866', 'shell_depth': '8.044622053', 'ground_storey_height': '4.131194824', 'upper_storey_height': '3.378213402', 'storeys': '3', 'door_width': '2.398906856', 'door_height': '2.935403188', 'door_local_x': '3.907645134', 'threshold_x': '3496.589749354', 'threshold_z': '3238.874446296', 'outward_x': '-0.925275762', 'outward_z': '0.379295090'}
PROFILE=['Foyer des plantes au matin', 'Foyer des plantes au matin', 'couple garde pots et petits râteaux', 'morning_plants', 'herbier', 'effets', 'pots', '6a5546', 'ac9674', '65766c', 'e3dac6', '554437', 'counter:planter:rake']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
