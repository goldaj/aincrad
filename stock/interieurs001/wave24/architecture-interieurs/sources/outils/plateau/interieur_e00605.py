"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00605'
SCENE='E00605'
ROW={'origin': 'E00605', 'entrance_id': '100605', 'model': 'Cite11', 'sx': '0.925555579', 'sy': '1.067284465', 'sz': '0.844827568', 'shell_width': '15.401244829', 'shell_depth': '8.651034300', 'ground_storey_height': '3.832618513', 'upper_storey_height': '3.319254686', 'storeys': '3', 'door_width': '2.091755608', 'door_height': '2.926494003', 'door_local_x': '0.000000000', 'threshold_x': '3797.856186905', 'threshold_z': '1421.038544617', 'outward_x': '0.142456174', 'outward_z': '-0.989801111'}
PROFILE=['Salle des cartes de promenades privées', 'Salle des cartes de promenades privées', 'habitants imaginent des chemins de cité', 'cartes_promenades', 'carte', 'effets', 'lettres', '6a5546', 'ac9674', '87697e', 'ded9ca', '554437', 'framed:routeboard:writingcase']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
