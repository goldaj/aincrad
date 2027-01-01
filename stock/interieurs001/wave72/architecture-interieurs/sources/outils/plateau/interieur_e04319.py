"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04319'
SCENE='E04319'
ROW={'origin': 'E04319', 'entrance_id': '104319', 'model': 'Cite0', 'sx': '1.146666670', 'sy': '1.035376430', 'sz': '1.003448275', 'shell_width': '19.080533387', 'shell_depth': '10.275310335', 'ground_storey_height': '3.964456349', 'upper_storey_height': '3.220020696', 'storeys': '2', 'door_width': '2.591466674', 'door_height': '2.839002170', 'door_local_x': '0.000000000', 'threshold_x': '3480.478228760', 'threshold_z': '2200.464257812', 'outward_x': '0.601117866', 'outward_z': '-0.799160379'}
PROFILE=['Remise des époussettes de tables à repas', 'Remise des époussettes de tables à repas', 'occupants partagent effets et formes', 'remise_des_époussettes_de_tables_à_repas', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:duster:breadboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
