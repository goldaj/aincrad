"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0053'
SCENE='L0053'
ROW={'origin': 'L0053', 'entrance_id': '300053', 'model': 'Logette1', 'sx': '1.392444968', 'sy': '0.954299986', 'sz': '1.281850338', 'shell_width': '12.988726664', 'shell_depth': '8.080784531', 'ground_storey_height': '3.863960645', 'upper_storey_height': '3.159687255', 'storeys': '2', 'door_width': '2.570453411', 'door_height': '2.745521061', 'door_local_x': '-4.187082019', 'threshold_x': '3482.941091809', 'threshold_z': '3127.340685234', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette du prêt de littérature', 'Logette du prêt de littérature', 'famille prête ses recueils de quartier', 'family_lending', 'volumes', 'effets', 'lettres', '516344', '69a15a', '6b4e73', 'c2e3b6', '73515e', 'vie']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
