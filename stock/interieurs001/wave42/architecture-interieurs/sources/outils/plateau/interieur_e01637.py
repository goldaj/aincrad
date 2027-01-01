"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01637'
SCENE='E01637'
ROW={'origin': 'E01637', 'entrance_id': '101637', 'model': 'Cite8', 'sx': '1.147777774', 'sy': '0.984602749', 'sz': '0.955172400', 'shell_width': '19.099022163', 'shell_depth': '9.780965380', 'ground_storey_height': '3.770043927', 'upper_storey_height': '3.062114550', 'storeys': '2', 'door_width': '2.593977770', 'door_height': '2.699780739', 'door_local_x': '0.000000000', 'threshold_x': '1618.307649689', 'threshold_z': '1685.326364746', 'outward_x': '0.506635789', 'outward_z': '0.862160181'}
PROFILE=['Atelier des jouets lestés', 'Atelier des jouets lestés', 'occupants partagent jetons et formes', 'atelier_des_jouets_lestés', 'jetons', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:top:scale']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
