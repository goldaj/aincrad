"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l1320'
SCENE='L1320'
ROW={'origin': 'L1320', 'entrance_id': '301320', 'model': 'Logette5', 'sx': '1.484314919', 'sy': '1.055400014', 'sz': '1.479143023', 'shell_width': '13.845689560', 'shell_depth': '9.324517620', 'ground_storey_height': '4.273314656', 'upper_storey_height': '3.494429446', 'storeys': '2', 'door_width': '2.740045340', 'door_height': '3.036385840', 'door_local_x': '4.463334960', 'threshold_x': '2560.999417101', 'threshold_z': '3890.716596772', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Foyer des semences de balcon', 'Foyer des semences de balcon', 'habitants classent semences et pots', 'balcony_seeds', 'herbier', 'effets', 'pots', '37584c', '5fa396', '905e6f', 'bce8e6', '756f56', 'vie']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
