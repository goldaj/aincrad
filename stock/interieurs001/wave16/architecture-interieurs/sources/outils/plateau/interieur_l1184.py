"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l1184'
SCENE='L1184'
ROW={'origin': 'L1184', 'entrance_id': '301184', 'model': 'Logette1', 'sx': '1.593436956', 'sy': '1.008399963', 'sz': '1.531302452', 'shell_width': '14.863579929', 'shell_depth': '9.653330658', 'ground_storey_height': '4.083011452', 'upper_storey_height': '3.338812279', 'storeys': '2', 'door_width': '2.941484622', 'door_height': '2.901166695', 'door_local_x': '-4.791464928', 'threshold_x': '3079.363274511', 'threshold_z': '2839.168497587', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des prêts de jardin', 'Foyer des prêts de jardin', 'voisins partagent outils et marqueurs', 'garden_borrow', 'herbier', 'effets', 'pots', '735741', 'b18b5f', '927b64', 'e5dcc9', '59422f', 'pairedplinth:rake:gardenlabel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
