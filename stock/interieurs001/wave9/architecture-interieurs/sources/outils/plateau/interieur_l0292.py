"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0292'
SCENE='L0292'
ROW={'origin': 'L0292', 'entrance_id': '300292', 'model': 'Logette1', 'sx': '1.244241550', 'sy': '1.061599970', 'sz': '1.306924302', 'shell_width': '11.606285174', 'shell_depth': '8.238850803', 'ground_storey_height': '4.298418278', 'upper_storey_height': '3.514957500', 'storeys': '2', 'door_width': '2.296869900', 'door_height': '3.054223113', 'door_local_x': '-3.741434339', 'threshold_x': '3514.814338257', 'threshold_z': '2851.072492397', 'outward_x': '0.222058618', 'outward_z': '0.975033317'}
PROFILE=['Logette : Marques de jardin', 'Marques de jardin', 'artisan voisin spécialisé en marques de jardin', 'gardenlabel', 'panneaux', 'réserve', 'pots', '444966', '757ebd', '735b4c', 'b6b9e3', '5c7554', 'atelier']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
