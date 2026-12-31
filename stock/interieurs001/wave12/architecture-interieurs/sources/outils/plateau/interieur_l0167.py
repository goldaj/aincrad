"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0167'
SCENE='L0167'
ROW={'origin': 'L0167', 'entrance_id': '300167', 'model': 'Logette5', 'sx': '1.345110608', 'sy': '1.000599980', 'sz': '1.262160473', 'shell_width': '12.547191750', 'shell_depth': '7.956659620', 'ground_storey_height': '4.051429320', 'upper_storey_height': '3.312986535', 'storeys': '2', 'door_width': '2.483074182', 'door_height': '2.878726143', 'door_local_x': '4.044747598', 'threshold_x': '2272.234376747', 'threshold_z': '3074.362852964', 'outward_x': '0.297375247', 'outward_z': '-0.954760683'}
PROFILE=['Logette des roues de jouets', 'Logette des roues de jouets', 'artisan de petites pièces de jouet', 'toy_wheels', 'pions', 'réserve', 'formes', '543644', 'b56777', '62958b', 'e0adb7', '546675', 'vie']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
