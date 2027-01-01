"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03054'
SCENE='E03054'
ROW={'origin': 'E03054', 'entrance_id': '103054', 'model': 'Cite11', 'sx': '1.351111081', 'sy': '1.091181874', 'sz': '1.178448323', 'shell_width': '22.482488390', 'shell_depth': '12.067310832', 'ground_storey_height': '3.918434111', 'upper_storey_height': '3.393575629', 'storeys': '3', 'door_width': '3.053511043', 'door_height': '2.992020699', 'door_local_x': '0.000000000', 'threshold_x': '3870.238783569', 'threshold_z': '1957.856013184', 'outward_x': '-0.212348243', 'outward_z': '0.977194056'}
PROFILE=['Cercle des joueuses de stratégie', 'Cercle des joueuses de stratégie', 'occupants partagent jetons et lettres', 'cercle_des_joueuses_de_stratégie', 'jetons', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:gameboard:ledgeropen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
