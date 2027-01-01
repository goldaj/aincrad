"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03102'
SCENE='E03102'
ROW={'origin': 'E03102', 'entrance_id': '103102', 'model': 'Cite8', 'sx': '1.152222200', 'sy': '1.026865602', 'sz': '1.045689660', 'shell_width': '19.172977411', 'shell_depth': '10.707862114', 'ground_storey_height': '3.931868388', 'upper_storey_height': '3.193552021', 'storeys': '2', 'door_width': '2.604022172', 'door_height': '2.815665479', 'door_local_x': '0.000000000', 'threshold_x': '4461.023897705', 'threshold_z': '1965.700563354', 'outward_x': '-0.402746701', 'outward_z': '0.915311474'}
PROFILE=['Foyer des messagers de ponts piétons', 'Foyer des messagers de ponts piétons', 'occupants partagent carte et formes', 'foyer_des_messagers_de_ponts_piétons', 'carte', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:bridge:bottle']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
