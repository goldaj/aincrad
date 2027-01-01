"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04549'
SCENE='E04549'
ROW={'origin': 'E04549', 'entrance_id': '104549', 'model': 'Cite4', 'sx': '1.039444432', 'sy': '1.086521864', 'sz': '1.042241349', 'shell_width': '17.296355350', 'shell_depth': '10.672551411', 'ground_storey_height': '4.160292217', 'upper_storey_height': '3.379082997', 'storeys': '2', 'door_width': '2.349144416', 'door_height': '2.979242951', 'door_local_x': '0.000000000', 'threshold_x': '3476.292875061', 'threshold_z': '2238.983066711', 'outward_x': '0.658295412', 'outward_z': '-0.752759690'}
PROFILE=['Maison des nettoyeurs de coffres de réserves', 'Maison des nettoyeurs de coffres de réserves', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_coffres_de_réserves', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:duster:memorybox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
