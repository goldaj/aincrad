"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02598'
SCENE='E02598'
ROW={'origin': 'E02598', 'entrance_id': '102598', 'model': 'Cite11', 'sx': '0.713888903', 'sy': '1.068867683', 'sz': '1.132758667', 'shell_width': '11.879111350', 'shell_depth': '11.599448750', 'ground_storey_height': '3.838303851', 'upper_storey_height': '3.324178495', 'storeys': '3', 'door_width': '1.613388921', 'door_height': '2.930835188', 'door_local_x': '0.000000000', 'threshold_x': '3691.119976349', 'threshold_z': '1859.862261963', 'outward_x': '0.356901028', 'outward_z': '-0.934142203'}
PROFILE=['Maison des lettres d amis', 'Maison des lettres d amis', 'occupants partagent lettres et souvenirs', 'maison_des_lettres_d_amis', 'lettres', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:quillstand:memorybox']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
