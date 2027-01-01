"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04383'
SCENE='E04383'
ROW={'origin': 'E04383', 'entrance_id': '104383', 'model': 'Cite1', 'sx': '0.877222193', 'sy': '1.121553183', 'sz': '1.251724128', 'shell_width': '14.596977288', 'shell_depth': '12.817655069', 'ground_storey_height': '4.191244243', 'upper_storey_height': '3.488030398', 'storeys': '3', 'door_width': '1.982522156', 'door_height': '3.075298827', 'door_local_x': '0.000000000', 'threshold_x': '3767.360302277', 'threshold_z': '2208.847537231', 'outward_x': '0.226311317', 'outward_z': '-0.974055023'}
PROFILE=['Cabinet des pots et navettes de la réserve', 'Cabinet des pots et navettes de la réserve', 'occupants partagent herbier et formes', 'cabinet_des_pots_et_navettes_de_la_réserve', 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:planter:shuttle']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
