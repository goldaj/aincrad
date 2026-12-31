"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e04318'
SCENE='E04318'
ROW={'origin': 'E04318', 'entrance_id': '104318', 'model': 'Rue3', 'sx': '1.033333342', 'sy': '1.060313940', 'sz': '1.168103433', 'shell_width': '17.194666814', 'shell_depth': '11.961379155', 'ground_storey_height': '4.087510239', 'upper_storey_height': '3.297576354', 'storeys': '3', 'door_width': '1.919933350', 'door_height': '2.829977906', 'door_local_x': '0.000000000', 'threshold_x': '2336.407859497', 'threshold_z': '2209.154819946', 'outward_x': '-0.634055921', 'outward_z': '0.773287197'}
PROFILE=['Atelier des carafes de table', 'Carafes de table', 'potier de carafes et coupes', 'carafes_vitrine', 'pots', 'étagères', 'tasses', '5e574c', 'b39d82', '65778e', 'e2d9c6', '8b6954', 'cabinet']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
