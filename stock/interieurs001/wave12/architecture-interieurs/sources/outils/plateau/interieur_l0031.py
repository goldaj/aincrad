"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0031'
SCENE='L0031'
ROW={'origin': 'L0031', 'entrance_id': '300031', 'model': 'Logette1', 'sx': '1.359425384', 'sy': '1.108600020', 'sz': '1.330285400', 'shell_width': '12.680719986', 'shell_depth': '8.386119160', 'ground_storey_height': '4.488721483', 'upper_storey_height': '3.670574668', 'storeys': '2', 'door_width': '2.509499260', 'door_height': '3.189442259', 'door_local_x': '-4.087792131', 'threshold_x': '2179.987190652', 'threshold_z': '4246.464768031', 'outward_x': '0.532581189', 'outward_z': '0.846378920'}
PROFILE=['Logette des coupes à grains', 'Logette des coupes à grains', 'fabricant de petits contenants', 'grain_cups', 'pots', 'réserve', 'herbier', '544336', 'a6925e', '4c5773', 'e0d2ad', '615475', 'vie']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
