"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02715'
SCENE='E02715'
ROW={'origin': 'E02715', 'entrance_id': '102715', 'model': 'Cite11', 'sx': '1.274444481', 'sy': '1.056352019', 'sz': '1.088793117', 'shell_width': '21.206756163', 'shell_depth': '11.149241516', 'ground_storey_height': '3.793360101', 'upper_storey_height': '3.285254780', 'storeys': '3', 'door_width': '2.880244527', 'door_height': '2.896517237', 'door_local_x': '0.000000000', 'threshold_x': '1965.220962524', 'threshold_z': '1890.087391663', 'outward_x': '-0.676104758', 'outward_z': '0.736805508'}
PROFILE=['Salle des cahiers de promenades', 'Salle des cahiers de promenades', 'occupants partagent carte et volumes', 'salle_des_cahiers_de_promenades', 'carte', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:routeboard:ledgeropen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
