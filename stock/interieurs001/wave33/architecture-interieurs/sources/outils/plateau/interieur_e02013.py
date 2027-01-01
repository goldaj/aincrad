"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02013'
SCENE='E02013'
ROW={'origin': 'E02013', 'entrance_id': '102013', 'model': 'Cite7', 'sx': '1.290555569', 'sy': '1.005873680', 'sz': '1.250862086', 'shell_width': '21.474844671', 'shell_depth': '12.808827761', 'ground_storey_height': '3.612092385', 'upper_storey_height': '3.128267145', 'storeys': '3', 'door_width': '2.916655586', 'door_height': '2.758105631', 'door_local_x': '0.000000000', 'threshold_x': '2869.320546722', 'threshold_z': '1751.150689697', 'outward_x': '-0.104528467', 'outward_z': '-0.994521895'}
PROFILE=['Maison des lettres d amis lointains', 'Maison des lettres d amis lointains', 'occupants partagent lettres et souvenirs', 'maison_des_lettres_d_amis_lointains', 'lettres', 'effets', 'souvenirs', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:writingcase:memorybox']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
