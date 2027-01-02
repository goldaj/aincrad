"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00625'
SCENE='E00625'
ROW={'origin': 'E00625', 'entrance_id': '100625', 'model': 'Cite11', 'sx': '1.075555551', 'sy': '0.923021853', 'sz': '1.128448277', 'shell_width': '17.897244374', 'shell_depth': '11.555310355', 'ground_storey_height': '3.314571474', 'upper_storey_height': '2.870597963', 'storeys': '3', 'door_width': '2.430755546', 'door_height': '2.530925921', 'door_local_x': '0.000000000', 'threshold_x': '2794.771797333', 'threshold_z': '1436.328508301', 'outward_x': '0.439939166', 'outward_z': '0.898027578'}
PROFILE=['Atelier des toupies pour tables de tissage', 'Atelier des toupies pour tables de tissage', 'occupants partagent formes et jetons', 'atelier_des_toupies_pour_tables_de_tissage', 'formes', 'effets', 'jetons', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:loom']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
