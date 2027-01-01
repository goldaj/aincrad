"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01804'
SCENE='E01804'
ROW={'origin': 'E01804', 'entrance_id': '101804', 'model': 'Cite1', 'sx': '1.167777754', 'sy': '0.998222351', 'sz': '1.222413825', 'shell_width': '19.431821829', 'shell_depth': '12.517517566', 'ground_storey_height': '3.730356926', 'upper_storey_height': '3.104471512', 'storeys': '3', 'door_width': '2.639177724', 'door_height': '2.737125687', 'door_local_x': '0.000000000', 'threshold_x': '4014.554095764', 'threshold_z': '1716.964235229', 'outward_x': '-0.564966992', 'outward_z': '0.825113506'}
PROFILE=['Atelier des toupies équilibrées', 'Atelier des toupies équilibrées', 'occupants partagent jetons et formes', 'atelier_des_toupies_équilibrées', 'jetons', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:top:measure']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
