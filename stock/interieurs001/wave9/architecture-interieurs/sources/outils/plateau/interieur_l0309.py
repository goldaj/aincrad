"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0309'
SCENE='L0309'
ROW={'origin': 'L0309', 'entrance_id': '300309', 'model': 'Logette1', 'sx': '1.250869611', 'sy': '1.108700037', 'sz': '1.290856126', 'shell_width': '11.668111736', 'shell_depth': '8.137557018', 'ground_storey_height': '4.489126450', 'upper_storey_height': '3.670905823', 'storeys': '2', 'door_width': '2.309105303', 'door_height': '3.189730006', 'door_local_x': '-3.761364922', 'threshold_x': '3224.739244503', 'threshold_z': '4592.460963194', 'outward_x': '0.923879572', 'outward_z': '-0.382683338'}
PROFILE=['Logette : Métiers miniatures', 'Métiers miniatures', 'artisan voisin spécialisé en métiers miniatures', 'loom', 'textile', 'réserve', 'cordes', '5c5078', '806cad', '8a825b', 'c7b6e3', '54755b', 'atelier']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
