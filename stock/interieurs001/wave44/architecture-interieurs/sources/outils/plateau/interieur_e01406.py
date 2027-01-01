"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01406'
SCENE='E01406'
ROW={'origin': 'E01406', 'entrance_id': '101406', 'model': 'Cite2', 'sx': '0.857222220', 'sy': '0.958950877', 'sz': '1.095689665', 'shell_width': '14.264177743', 'shell_depth': '11.219862174', 'ground_storey_height': '3.865530986', 'upper_storey_height': '2.982337228', 'storeys': '2', 'door_width': '1.937322217', 'door_height': '2.629443305', 'door_local_x': '0.000000000', 'threshold_x': '2481.979313850', 'threshold_z': '1639.692951050', 'outward_x': '0.097930294', 'outward_z': '0.995193277'}
PROFILE=['Maison des goûters des apprentis', 'Maison des goûters des apprentis', 'occupants partagent formes et jetons', 'maison_des_goûters_des_apprentis', 'formes', 'effets', 'jetons', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:breadboard:gameboard']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
