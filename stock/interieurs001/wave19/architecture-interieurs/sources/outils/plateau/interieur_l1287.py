"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1287'
SCENE='L1287'
ROW={'origin': 'L1287', 'entrance_id': '301287', 'model': 'Logette0', 'sx': '1.528580546', 'sy': '1.012500048', 'sz': '1.509320259', 'shell_width': '14.258599337', 'shell_depth': '9.514754913', 'ground_storey_height': '4.099612693', 'upper_storey_height': '3.352387658', 'storeys': '3', 'door_width': '2.821759689', 'door_height': '2.912962637', 'door_local_x': '0.000000000', 'threshold_x': '2871.199897934', 'threshold_z': '4009.330079680', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des lectures de voisinage', 'Logette des lectures de voisinage', 'voisins échangent carnets et lectures', 'lectures_voisinage', 'volumes', 'effets', 'lettres', '6a5546', 'ac9674', '9a7567', 'e5dcc9', '554437', 'framed:bookrest:quillstand']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
