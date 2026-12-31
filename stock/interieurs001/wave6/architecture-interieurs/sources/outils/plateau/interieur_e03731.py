"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03731'
SCENE='E03731'
ROW={'origin': 'E03731', 'entrance_id': '103731', 'model': 'Cite11', 'sx': '1.255555516', 'sy': '1.089898348', 'sz': '0.836206892', 'shell_width': '20.892443781', 'shell_depth': '8.562758579', 'ground_storey_height': '3.913824967', 'upper_storey_height': '3.389583862', 'storeys': '3', 'door_width': '2.837555466', 'door_height': '2.988501270', 'door_local_x': '0.000000000', 'threshold_x': '3919.231172256', 'threshold_z': '2102.532481995', 'outward_x': '-0.261346954', 'outward_z': '0.965244927'}
PROFILE=['Maison des amateurs de lanternes de table', 'Lanternes de table', 'voisins qui composent petits luminaires', 'lanternes_table', 'lampes', 'étagères', 'tasses', '533e61', 'a96aba', '77664f', 'd9afde', '577571', 'galerie']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
