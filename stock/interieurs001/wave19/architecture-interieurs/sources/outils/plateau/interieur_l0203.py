"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0203'
SCENE='L0203'
ROW={'origin': 'L0203', 'entrance_id': '300203', 'model': 'Logette3', 'sx': '1.290818904', 'sy': '0.973100007', 'sz': '1.300860198', 'shell_width': '12.040758736', 'shell_depth': '8.200622686', 'ground_storey_height': '3.940081927', 'upper_storey_height': '3.221934122', 'storeys': '3', 'door_width': '2.382851697', 'door_height': '2.799608719', 'door_local_x': '0.000000000', 'threshold_x': '3344.769083752', 'threshold_z': '2980.322458641', 'outward_x': '-0.276979324', 'outward_z': '0.960875879'}
PROFILE=['Foyer des souvenirs de voyage', 'Foyer des souvenirs de voyage', 'amis conservent petits accessoires et carnets', 'souvenirs_voyage', 'souvenirs', 'effets', 'lettres', '6a5546', 'ac9674', '627e78', 'e5dcc9', '554437', 'desk:memorybox:quillstand']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
