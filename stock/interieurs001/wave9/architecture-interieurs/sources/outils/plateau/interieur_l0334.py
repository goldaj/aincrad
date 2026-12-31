"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3_1 import construire as build,lancer
CLE='l0334'
SCENE='L0334'
ROW={'origin': 'L0334', 'entrance_id': '300334', 'model': 'Logette1', 'sx': '1.257556285', 'sy': '0.962000012', 'sz': '1.272757430', 'shell_width': '11.730485022', 'shell_depth': '8.023462842', 'ground_storey_height': '3.895138050', 'upper_storey_height': '3.185182041', 'storeys': '2', 'door_width': '2.321448901', 'door_height': '2.767674036', 'door_local_x': '-3.781471748', 'threshold_x': '3159.015605168', 'threshold_z': '3293.114478716', 'outward_x': '0.532137637', 'outward_z': '-0.846657862'}
PROFILE=['Logette : Tambours à broder', 'Tambours à broder', 'artisan voisin spécialisé en tambours à broder', 'embroidery', 'textile', 'réserve', 'cordes', '564466', '9570b5', '929562', 'd1b6e3', '547563', 'atelier']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
