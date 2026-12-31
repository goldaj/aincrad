"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0067'
SCENE='L0067'
ROW={'origin': 'L0067', 'entrance_id': '300067', 'model': 'Logette0', 'sx': '1.378981206', 'sy': '1.029800057', 'sz': '1.285619475', 'shell_width': '12.863136694', 'shell_depth': '8.104545171', 'ground_storey_height': '4.169660432', 'upper_storey_height': '3.409667990', 'storeys': '3', 'door_width': '2.545599307', 'door_height': '2.962734765', 'door_local_x': '0.000000000', 'threshold_x': '2233.685036762', 'threshold_z': '2606.380848326', 'outward_x': '-0.436802146', 'outward_z': '0.899557605'}
PROFILE=['Logette : Peignes de métier', 'Peignes de métier', 'artisan voisin spécialisé en peignes de métier', 'comb', 'textile', 'réserve', 'rouleaux', '787750', 'b5b470', '5b728a', 'e1e3b6', '715475', 'atelier']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
