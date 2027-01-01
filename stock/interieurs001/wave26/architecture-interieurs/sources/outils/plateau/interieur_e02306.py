"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02306'
SCENE='E02306'
ROW={'origin': 'E02306', 'entrance_id': '102306', 'model': 'Cite8', 'sx': '0.875555526', 'sy': '1.032662511', 'sz': '1.061206867', 'shell_width': '14.569243948', 'shell_depth': '10.866758316', 'ground_storey_height': '3.954064754', 'upper_storey_height': '3.211580409', 'storeys': '2', 'door_width': '1.978755488', 'door_height': '2.831560605', 'door_local_x': '0.000000000', 'threshold_x': '2705.701142273', 'threshold_z': '1806.645023193', 'outward_x': '-0.577715165', 'outward_z': '-0.816238438'}
PROFILE=['Atelier des jeux de mémoire du foyer', 'Atelier des jeux de mémoire du foyer', 'occupants partagent jetons et souvenirs', 'jeux_de_mémoire_du_foyer', 'jetons', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:gameboard:memorybox']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
