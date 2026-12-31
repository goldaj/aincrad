"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0352'
SCENE='L0352'
ROW={'origin': 'L0352', 'entrance_id': '300352', 'model': 'Logette5', 'sx': '1.259251875', 'sy': '0.988699973', 'sz': '1.264595307', 'shell_width': '11.746301485', 'shell_depth': '7.972008818', 'ground_storey_height': '4.003246189', 'upper_storey_height': '3.273585609', 'storeys': '2', 'door_width': '2.324578960', 'door_height': '2.844489821', 'door_local_x': '3.786570387', 'threshold_x': '3463.837921473', 'threshold_z': '2849.510386050', 'outward_x': '0.382683355', 'outward_z': '0.923879565'}
PROFILE=['Foyer des petits bâtisseurs', 'Petits bâtisseurs', 'famille qui assemble maquettes de maisons', 'modelhome', 'maquette', 'maquettes', 'plans', '57443d', '9e7d62', '749ea8', 'e3ccb6', '605475', 'vie']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
