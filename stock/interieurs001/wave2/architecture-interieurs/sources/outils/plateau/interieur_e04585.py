"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e04585'
SCENE='E04585'
ROW={'origin': 'E04585', 'entrance_id': '104585', 'model': 'Rue2', 'sx': '0.776666682', 'sy': '0.971420944', 'sz': '1.131034467', 'shell_width': '12.923733593', 'shell_depth': '11.581792943', 'ground_storey_height': '3.712770847', 'upper_storey_height': '3.021119135', 'storeys': '2', 'door_width': '1.443046696', 'door_height': '2.592722499', 'door_local_x': '0.000000000', 'threshold_x': '2602.507011719', 'threshold_z': '2252.594498596', 'outward_x': '-0.553100766', 'outward_z': '0.833114364'}
PROFILE=['Draperie des rubans de cérémonie', 'Rubans de cérémonie', 'drapier de rubans et tissu de fête', 'rubans_metier', 'textile', 'bancs', 'rouleaux', '6f4943', 'ad8f65', '76547d', 'e6d2c2', '627a72', 'galerie']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
