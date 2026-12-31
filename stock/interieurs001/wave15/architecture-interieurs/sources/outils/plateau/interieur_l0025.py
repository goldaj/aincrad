"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9 import construire as build,lancer
CLE='l0025'
SCENE='L0025'
ROW={'origin': 'L0025', 'entrance_id': '300025', 'model': 'Logette5', 'sx': '1.401399993', 'sy': '1.080299973', 'sz': '1.297093236', 'shell_width': '13.072259131', 'shell_depth': '8.176875761', 'ground_storey_height': '4.374134593', 'upper_storey_height': '3.576873212', 'storeys': '2', 'door_width': '2.586984386', 'door_height': '3.108023024', 'door_local_x': '4.214009778', 'threshold_x': '3462.647014753', 'threshold_z': '4586.689646315', 'outward_x': '0.923879570', 'outward_z': '-0.382683343'}
PROFILE=['Logette du réparateur de manches', 'Logette du réparateur de manches', 'artisan de petits manches de bois inertes', 'handle_work', 'formes', 'effets', 'cordes', '735741', 'b18b5f', '8b6656', 'e9dfcf', '59422f', 'bench:comb:moulding']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
