"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0337'
SCENE='L0337'
ROW={'origin': 'L0337', 'entrance_id': '300337', 'model': 'Logette2', 'sx': '1.236964950', 'sy': '1.092599988', 'sz': '1.293174046', 'shell_width': '11.538409053', 'shell_depth': '8.152169184', 'ground_storey_height': '4.423937351', 'upper_storey_height': '3.617598560', 'storeys': '3', 'door_width': '2.283437298', 'door_height': '3.143410165', 'door_local_x': '3.719553604', 'threshold_x': '2331.160505434', 'threshold_z': '4390.990980259', 'outward_x': '-0.382683336', 'outward_z': '0.923879573'}
PROFILE=['Logette : Boîtes à graines', 'Boîtes à graines', 'artisan voisin spécialisé en boîtes à graines', 'seedbox', 'boites', 'réserve', 'pots', '765078', 'a467a6', '5f734c', 'e3b6e1', '547571', 'atelier']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
