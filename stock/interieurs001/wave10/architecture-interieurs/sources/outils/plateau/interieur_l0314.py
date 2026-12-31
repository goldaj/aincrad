"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0314'
SCENE='L0314'
ROW={'origin': 'L0314', 'entrance_id': '300314', 'model': 'Logette2', 'sx': '1.251172051', 'sy': '0.978299975', 'sz': '1.288484125', 'shell_width': '11.670932893', 'shell_depth': '8.122603926', 'ground_storey_height': '3.961136600', 'upper_storey_height': '3.239151219', 'storeys': '3', 'door_width': '2.309663606', 'door_height': '2.814569029', 'door_local_x': '3.762274358', 'threshold_x': '2397.007364225', 'threshold_z': '3270.980017435', 'outward_x': '0.236160193', 'outward_z': '-0.971714137'}
PROFILE=['Logette des petits peintres de rue', 'Peintres de rue', 'colocation de peintres d’ornement', 'paintstudy', 'graphique', 'papiers', 'formes', '60435e', 'b570a6', '75a874', 'e3b6d7', '547275', 'vie']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
