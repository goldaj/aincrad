"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e00645'
SCENE='E00645'
ROW={'origin': 'E00645', 'entrance_id': '100645', 'model': 'Cite3', 'sx': '1.313888875', 'sy': '1.075290322', 'sz': '1.131034471', 'shell_width': '21.863110878', 'shell_depth': '11.581792980', 'ground_storey_height': '3.861367547', 'upper_storey_height': '3.344152902', 'storeys': '3', 'door_width': '2.969388857', 'door_height': '2.948446064', 'door_local_x': '0.000000000', 'threshold_x': '2484.758373413', 'threshold_z': '1441.561323242', 'outward_x': '-0.566693860', 'outward_z': '0.823928437'}
PROFILE=['Foyer des joueurs de mots', 'Jeux de mots', 'amis qui composent des énigmes figuratives', 'table_rouleaux', 'manuscrit', 'banquettes', 'boites', '756149', 'aa8f68', '8a515d', 'e6d9ba', '685843', 'salon']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
