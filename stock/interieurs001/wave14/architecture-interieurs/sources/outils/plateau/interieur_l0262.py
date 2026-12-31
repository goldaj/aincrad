"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0262'
SCENE='L0262'
ROW={'origin': 'L0262', 'entrance_id': '300262', 'model': 'Logette4', 'sx': '1.337716114', 'sy': '1.016899943', 'sz': '1.229345273', 'shell_width': '12.478215914', 'shell_depth': '7.749792598', 'ground_storey_height': '4.117427871', 'upper_storey_height': '3.366955712', 'storeys': '3', 'door_width': '2.469423947', 'door_height': '2.925621137', 'door_local_x': '0.000000000', 'threshold_x': '2242.317974640', 'threshold_z': '3259.466116354', 'outward_x': '0.923879579', 'outward_z': '-0.382683320'}
PROFILE=['Logette des graines en partage', 'Logette des graines en partage', 'amis échangent petites semences de jardin', 'seed_exchange', 'herbier', 'effets', 'pots', '4d4463', '7c5aa1', '748a5e', 'c9b6e3', '51735c', 'vie']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
