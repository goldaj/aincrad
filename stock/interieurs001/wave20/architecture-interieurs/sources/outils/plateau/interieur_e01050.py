"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e01050'
SCENE='E01050'
ROW={'origin': 'E01050', 'entrance_id': '101050', 'model': 'Cite1', 'sx': '1.016666669', 'sy': '1.022347569', 'sz': '1.144827584', 'shell_width': '16.917333372', 'shell_depth': '11.723034462', 'ground_storey_height': '3.820512867', 'upper_storey_height': '3.179500941', 'storeys': '3', 'door_width': '2.297666672', 'door_height': '2.803277035', 'door_local_x': '0.000000000', 'threshold_x': '3964.769645386', 'threshold_z': '1541.385330811', 'outward_x': '0.629456003', 'outward_z': '-0.777036126'}
PROFILE=['Atelier des attaches de sac', 'Atelier des attaches de sac', 'artisans de petits fermoirs et échantillons de cuir', 'attaches_sac', 'sacs', 'effets', 'formes', '574b41', '988776', '9a7567', 'e5dcc9', '463b33', 'chestdesk:clasp:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
