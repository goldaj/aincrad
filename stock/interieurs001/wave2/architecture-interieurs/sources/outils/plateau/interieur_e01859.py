"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e01859'
SCENE='E01859'
ROW={'origin': 'E01859', 'entrance_id': '101859', 'model': 'Cite6', 'sx': '1.437777828', 'sy': '0.967225730', 'sz': '0.842241372', 'shell_width': '23.924623061', 'shell_depth': '8.624551650', 'ground_storey_height': '3.898886919', 'upper_storey_height': '3.008072022', 'storeys': '2', 'door_width': '3.249377892', 'door_height': '2.652132953', 'door_local_x': '0.000000000', 'threshold_x': '2113.598296204', 'threshold_z': '1727.309915161', 'outward_x': '-0.489686820', 'outward_z': '0.871898399'}
PROFILE=['Cercle des lanternes de papier', 'Lanternes de papier', 'voisins créant des lanternes décoratives', 'papier_suspendu', 'lanternes', 'étagères', 'textile', '675047', 'c2a17b', '8e6560', 'efdfbf', '6a7462', 'atelier']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
