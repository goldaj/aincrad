"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l1208'
SCENE='L1208'
ROW={'origin': 'L1208', 'entrance_id': '301208', 'model': 'Logette3', 'sx': '1.597602963', 'sy': '1.086400032', 'sz': '1.509302378', 'shell_width': '14.902440443', 'shell_depth': '9.514642189', 'ground_storey_height': '4.398833730', 'upper_storey_height': '3.597070506', 'storeys': '3', 'door_width': '2.949175071', 'door_height': '3.125572892', 'door_local_x': '0.000000000', 'threshold_x': '3015.541012501', 'threshold_z': '4047.379882906', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette : Trieurs de perles', 'Trieurs de perles', 'artisan voisin spécialisé en trieurs de perles', 'beadtray', 'jetons', 'réserve', 'formes', '6f4d4a', 'ad716c', '4c7364', 'e3bcb6', '545575', 'atelier']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
