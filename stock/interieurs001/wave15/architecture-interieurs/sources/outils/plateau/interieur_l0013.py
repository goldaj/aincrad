"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9 import construire as build,lancer
CLE='l0013'
SCENE='L0013'
ROW={'origin': 'L0013', 'entrance_id': '300013', 'model': 'Logette4', 'sx': '1.402665273', 'sy': '1.070899963', 'sz': '1.308435987', 'shell_width': '13.084061669', 'shell_depth': '8.248380464', 'ground_storey_height': '4.336073952', 'upper_storey_height': '3.545749779', 'storeys': '3', 'door_width': '2.589320094', 'door_height': '3.080979195', 'door_local_x': '0.000000000', 'threshold_x': '2174.719283947', 'threshold_z': '3039.698415867', 'outward_x': '-0.360973637', 'outward_z': '0.932576020'}
PROFILE=['Foyer des cartes de voisinage', 'Foyer des cartes de voisinage', 'voisins organisent quelques visites', 'neighbor_cards', 'carte', 'effets', 'lettres', '63503c', 'a48764', '627e78', 'e5dcc9', '504033', 'desk:memorybox:slate']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
