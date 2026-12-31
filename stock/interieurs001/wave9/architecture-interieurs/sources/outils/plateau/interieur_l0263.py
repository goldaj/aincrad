"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0263'
SCENE='L0263'
ROW={'origin': 'L0263', 'entrance_id': '300263', 'model': 'Logette5', 'sx': '1.268870473', 'sy': '1.006800056', 'sz': '1.293900432', 'shell_width': '11.836023771', 'shell_depth': '8.156748326', 'ground_storey_height': '4.076533425', 'upper_storey_height': '3.333514984', 'storeys': '2', 'door_width': '2.342334893', 'door_height': '2.896563760', 'door_local_x': '3.815493512', 'threshold_x': '3014.889761861', 'threshold_z': '3246.466404295', 'outward_x': '0.058086633', 'outward_z': '-0.998311546'}
PROFILE=['Logette : Fermoirs de sacs', 'Fermoirs de sacs', 'artisan voisin spécialisé en fermoirs de sacs', 'clasp', 'sacs', 'réserve', 'etuis', '446066', '6799a6', '8a5b68', 'b6d7e3', '727554', 'atelier']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
