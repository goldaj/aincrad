"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1203'
SCENE='L1203'
ROW={'origin': 'L1203', 'entrance_id': '301203', 'model': 'Logette1', 'sx': '1.591179013', 'sy': '1.107699990', 'sz': '1.518168688', 'shell_width': '14.842517836', 'shell_depth': '9.570535408', 'ground_storey_height': '4.485077261', 'upper_storey_height': '3.667594668', 'storeys': '2', 'door_width': '2.937316458', 'door_height': '3.186852872', 'door_local_x': '-4.784675293', 'threshold_x': '2568.731942576', 'threshold_z': '3958.884655828', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer des lectures de saison', 'Foyer des lectures de saison', 'couple lit cartes et récits domestiques', 'lectures_saison', 'carte', 'effets', 'lettres', '735741', 'b18b5f', '65766c', 'e3dac6', '59422f', 'desk:bookrest:quillstand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
