"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00738'
SCENE='E00738'
ROW={'origin': 'E00738', 'entrance_id': '100738', 'model': 'Cite8', 'sx': '0.979444431', 'sy': '1.002519250', 'sz': '0.924137931', 'shell_width': '16.297955334', 'shell_depth': '9.463172414', 'ground_storey_height': '3.838646208', 'upper_storey_height': '3.117834867', 'storeys': '2', 'door_width': '2.213544414', 'door_height': '2.748907783', 'door_local_x': '0.000000000', 'threshold_x': '3647.016223946', 'threshold_z': '1460.856187744', 'outward_x': '0.126025829', 'outward_z': '-0.992026961'}
PROFILE=['Atelier des étalons de balance', 'Atelier des étalons de balance', 'occupants partagent plans et formes', 'atelier_des_étalons_de_balance', 'plans', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:scale:measure']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
