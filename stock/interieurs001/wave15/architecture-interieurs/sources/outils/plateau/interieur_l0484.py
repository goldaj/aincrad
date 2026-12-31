"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0484'
SCENE='L0484'
ROW={'origin': 'L0484', 'entrance_id': '300484', 'model': 'Logette0', 'sx': '1.093132574', 'sy': '0.984399974', 'sz': '1.152658249', 'shell_width': '10.196740649', 'shell_depth': '7.266357599', 'ground_storey_height': '3.985835496', 'upper_storey_height': '3.259348315', 'storeys': '3', 'door_width': '2.017922731', 'door_height': '2.832118726', 'door_local_x': '0.000000000', 'threshold_x': '2145.854820273', 'threshold_z': '2607.596781279', 'outward_x': '0.430826421', 'outward_z': '-0.902434815'}
PROFILE=['Foyer des plans d’ameublement', 'Foyer des plans d’ameublement', 'habitant dessine modèles de bois', 'furniture_plans', 'plans', 'effets', 'formes', '735741', 'b18b5f', '6c8390', 'e9dfcf', '59422f', 'desk:moulding:slate']
INDEX=16
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
