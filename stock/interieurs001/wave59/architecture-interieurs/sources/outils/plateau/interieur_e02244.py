"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02244'
SCENE='E02244'
ROW={'origin': 'E02244', 'entrance_id': '102244', 'model': 'Cite0', 'sx': '1.058888907', 'sy': '1.066334367', 'sz': '1.183620726', 'shell_width': '17.619911409', 'shell_depth': '12.120276235', 'ground_storey_height': '4.082994290', 'upper_storey_height': '3.316299881', 'storeys': '2', 'door_width': '2.393088929', 'door_height': '2.923888834', 'door_local_x': '0.000000000', 'threshold_x': '1751.309241943', 'threshold_z': '1806.348538208', 'outward_x': '0.488316661', 'outward_z': '0.872666511'}
PROFILE=['Foyer des préparateurs de pains aux épices', 'Foyer des préparateurs de pains aux épices', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_aux_épices', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
