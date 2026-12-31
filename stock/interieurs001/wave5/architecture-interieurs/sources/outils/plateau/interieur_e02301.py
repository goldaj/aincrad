"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e02301'
SCENE='E02301'
ROW={'origin': 'E02301', 'entrance_id': '102301', 'model': 'Cite3', 'sx': '0.963333312', 'sy': '1.053210735', 'sz': '1.248275880', 'shell_width': '16.029866318', 'shell_depth': '12.782345011', 'ground_storey_height': '3.782079751', 'upper_storey_height': '3.275485387', 'storeys': '3', 'door_width': '2.177133286', 'door_height': '2.887903836', 'door_local_x': '0.000000000', 'threshold_x': '3205.571836853', 'threshold_z': '1815.122893982', 'outward_x': '-0.602093754', 'outward_z': '0.798425395'}
PROFILE=['Maison du rituel du thé entre voisins', 'Thé entre voisins', 'voisins qui partagent un thé décoratif', 'the_desserte', 'tasses', 'banquettes', 'pots', '79543d', 'c7a77b', '75885e', 'ecdfbc', '96684d', 'salon']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
