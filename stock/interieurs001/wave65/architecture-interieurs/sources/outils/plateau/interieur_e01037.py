"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01037'
SCENE='E01037'
ROW={'origin': 'E01037', 'entrance_id': '101037', 'model': 'Cite3', 'sx': '1.181666627', 'sy': '0.934537470', 'sz': '0.980172421', 'shell_width': '19.662932665', 'shell_depth': '10.036965592', 'ground_storey_height': '3.355924056', 'upper_storey_height': '2.906411533', 'storeys': '3', 'door_width': '2.670566576', 'door_height': '2.562501744', 'door_local_x': '0.000000000', 'threshold_x': '1698.722218628', 'threshold_z': '1547.217205505', 'outward_x': '0.516533348', 'outward_z': '0.856267073'}
PROFILE=['Foyer des semis de plantes à fleurs bleues', 'Foyer des semis de plantes à fleurs bleues', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_fleurs_bleues', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:planter:bottle']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
