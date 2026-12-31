"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l1248'
SCENE='L1248'
ROW={'origin': 'L1248', 'entrance_id': '301248', 'model': 'Logette5', 'sx': '1.531074643', 'sy': '0.943799973', 'sz': '1.540766478', 'shell_width': '14.281864271', 'shell_depth': '9.712991875', 'ground_storey_height': '3.821446089', 'upper_storey_height': '3.124921709', 'storeys': '2', 'door_width': '2.826363791', 'door_height': '2.715312521', 'door_local_x': '4.603941452', 'threshold_x': '2650.360158137', 'threshold_z': '3997.116029346', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette de la table des voyageurs', 'Logette de la table des voyageurs', 'pensionnaires gardent petites affaires', 'traveler_items', 'sacs', 'effets', 'souvenirs', '63503c', 'a48764', '9a7567', 'e5dcc9', '504033', 'shelf:bottle:memorybox']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
