"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0359'
SCENE='L0359'
ROW={'origin': 'L0359', 'entrance_id': '300359', 'model': 'Logette5', 'sx': '1.272428546', 'sy': '0.959399998', 'sz': '1.243259389', 'shell_width': '11.869213482', 'shell_depth': '7.837507191', 'ground_storey_height': '3.884610593', 'upper_storey_height': '3.176573394', 'storeys': '2', 'door_width': '2.348903097', 'door_height': '2.760193795', 'door_local_x': '3.826192639', 'threshold_x': '3447.892783158', 'threshold_z': '2674.163556874', 'outward_x': '-0.207229046', 'outward_z': '-0.978292452'}
PROFILE=['Logette : Toupies en bois', 'Toupies en bois', 'artisan voisin spécialisé en toupies en bois', 'top', 'pions', 'réserve', 'jetons', '664460', 'ad6ca0', '5f7e53', 'e3b6d7', '547275', 'atelier']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
