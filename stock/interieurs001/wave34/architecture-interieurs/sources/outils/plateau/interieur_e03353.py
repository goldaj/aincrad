"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03353'
SCENE='E03353'
ROW={'origin': 'E03353', 'entrance_id': '103353', 'model': 'Cite1', 'sx': '0.950555550', 'sy': '1.039075732', 'sz': '1.140517249', 'shell_width': '15.817244350', 'shell_depth': '11.678896627', 'ground_storey_height': '3.883026011', 'upper_storey_height': '3.231525527', 'storeys': '3', 'door_width': '2.148255543', 'door_height': '2.849145658', 'door_local_x': '0.000000000', 'threshold_x': '1944.781300354', 'threshold_z': '2015.746578064', 'outward_x': '-0.614560588', 'outward_z': '0.788869624'}
PROFILE=['Cercle des petites peintures de pots', 'Cercle des petites peintures de pots', 'occupants partagent graphique et formes', 'cercle_des_petites_peintures_de_pots', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:bottle:pigmenttray']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
