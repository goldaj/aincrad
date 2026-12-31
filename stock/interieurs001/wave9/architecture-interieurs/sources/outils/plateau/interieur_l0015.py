"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0015'
SCENE='L0015'
ROW={'origin': 'L0015', 'entrance_id': '300015', 'model': 'Logette4', 'sx': '1.387915143', 'sy': '1.080999970', 'sz': '1.320282463', 'shell_width': '12.946472451', 'shell_depth': '8.323060647', 'ground_storey_height': '4.376968880', 'upper_storey_height': '3.579190902', 'storeys': '3', 'door_width': '2.562091353', 'door_height': '3.110036915', 'door_local_x': '0.000000000', 'threshold_x': '3393.949219912', 'threshold_z': '3687.907017890', 'outward_x': '-0.980955060', 'outward_z': '-0.194234834'}
PROFILE=['Logette : Ardoises à lettres', 'Ardoises à lettres', 'artisan voisin spécialisé en ardoises à lettres', 'slate', 'graphique', 'réserve', 'plumes', '665644', 'a68967', '4c7073', 'e3d1b6', '635475', 'atelier']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
