"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01302'
SCENE='E01302'
ROW={'origin': 'E01302', 'entrance_id': '101302', 'model': 'Cite1', 'sx': '1.123333334', 'sy': '1.063426733', 'sz': '0.952586193', 'shell_width': '18.692266685', 'shell_depth': '9.754482611', 'ground_storey_height': '3.974025701', 'upper_storey_height': '3.307257140', 'storeys': '3', 'door_width': '2.538733336', 'door_height': '2.915916102', 'door_local_x': '0.000000000', 'threshold_x': '2428.342323322', 'threshold_z': '1614.209602356', 'outward_x': '0.055821505', 'outward_z': '0.998440764'}
PROFILE=['Atelier des coffrets de jeux', 'Atelier des coffrets de jeux', 'occupants partagent jetons et formes', 'atelier_des_coffrets_de_jeux', 'jetons', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:memorybox:gameboard']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
