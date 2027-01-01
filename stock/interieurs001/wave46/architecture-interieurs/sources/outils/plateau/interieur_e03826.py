"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03826'
SCENE='E03826'
ROW={'origin': 'E03826', 'entrance_id': '103826', 'model': 'Cite1', 'sx': '1.304444395', 'sy': '1.119977474', 'sz': '1.197413740', 'shell_width': '21.705954733', 'shell_depth': '12.261516695', 'ground_storey_height': '4.185355821', 'upper_storey_height': '3.483129945', 'storeys': '3', 'door_width': '2.948044333', 'door_height': '3.070978234', 'door_local_x': '0.000000000', 'threshold_x': '3476.589118805', 'threshold_z': '2111.580346680', 'outward_x': '0.241244445', 'outward_z': '-0.970464383'}
PROFILE=['Cercle des architectes lecteurs', 'Cercle des architectes lecteurs', 'occupants partagent formes et lettres', 'cercle_des_architectes_lecteurs', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:modelarch:ledgeropen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
