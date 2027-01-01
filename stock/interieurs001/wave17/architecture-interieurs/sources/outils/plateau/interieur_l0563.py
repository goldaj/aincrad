"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0563'
SCENE='L0563'
ROW={'origin': 'L0563', 'entrance_id': '300563', 'model': 'Logette0', 'sx': '1.056929712', 'sy': '0.977299988', 'sz': '1.121182836', 'shell_width': '9.859040354', 'shell_depth': '7.067936595', 'ground_storey_height': '3.957087653', 'upper_storey_height': '3.235840261', 'storeys': '3', 'door_width': '1.951092248', 'door_height': '2.811692066', 'door_local_x': '0.000000000', 'threshold_x': '2511.609978153', 'threshold_z': '2801.416879758', 'outward_x': '0.707107148', 'outward_z': '-0.707106415'}
PROFILE=['Logette des ornements de maison', 'Logette des ornements de maison', 'habitant expose petites clochettes et anneaux', 'home_ornaments', 'souvenirs', 'effets', 'formes', '6a5546', 'ac9674', '6f728a', 'ded9ca', '554437', 'pairedplinth:bell:rings']
INDEX=15
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
