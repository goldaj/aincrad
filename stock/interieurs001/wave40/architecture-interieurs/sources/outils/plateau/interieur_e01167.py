"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01167'
SCENE='E01167'
ROW={'origin': 'E01167', 'entrance_id': '101167', 'model': 'Cite3', 'sx': '1.213333355', 'sy': '0.989906907', 'sz': '1.112931071', 'shell_width': '20.189867031', 'shell_depth': '11.396414166', 'ground_storey_height': '3.554755703', 'upper_storey_height': '3.078610481', 'storeys': '3', 'door_width': '2.742133383', 'door_height': '2.714324739', 'door_local_x': '0.000000000', 'threshold_x': '2258.916997223', 'threshold_z': '1570.209062500', 'outward_x': '-0.077763096', 'outward_z': '-0.996971866'}
PROFILE=['Salon des conteurs de cartes', 'Salon des conteurs de cartes', 'occupants partagent lettres et carte', 'salon_des_conteurs_de_cartes', 'lettres', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:bookrest:routeboard']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
