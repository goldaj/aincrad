"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0112'
SCENE='L0112'
ROW={'origin': 'L0112', 'entrance_id': '300112', 'model': 'Logette4', 'sx': '1.383647367', 'sy': '1.053599954', 'sz': '1.252061555', 'shell_width': '12.906662637', 'shell_depth': '7.892996043', 'ground_storey_height': '4.266026212', 'upper_storey_height': '3.488469447', 'storeys': '3', 'door_width': '2.554213039', 'door_height': '3.031207067', 'door_local_x': '0.000000000', 'threshold_x': '3397.052357635', 'threshold_z': '3935.591914673', 'outward_x': '-0.961069077', 'outward_z': '0.276308214'}
PROFILE=['Foyer des notes de terrain', 'Foyer des notes de terrain', 'amis conservent leurs itinéraires', 'field_notes', 'carte', 'effets', 'lettres', '63503c', 'a48764', '87697e', 'e8e0d2', '504033', 'framed:slate:bookrest']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
