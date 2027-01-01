"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00854'
SCENE='E00854'
ROW={'origin': 'E00854', 'entrance_id': '100854', 'model': 'Cite1', 'sx': '1.376111056', 'sy': '0.969932258', 'sz': '1.043103462', 'shell_width': '22.898487966', 'shell_depth': '10.681379447', 'ground_storey_height': '3.624636849', 'upper_storey_height': '3.016489323', 'storeys': '3', 'door_width': '3.110010986', 'door_height': '2.659554252', 'door_local_x': '0.000000000', 'threshold_x': '3702.431549988', 'threshold_z': '1501.740678101', 'outward_x': '-0.201932686', 'outward_z': '0.979399403'}
PROFILE=['Cercle des joueurs de sentiers', 'Cercle des joueurs de sentiers', 'occupants partagent jetons et carte', 'cercle_des_joueurs_de_sentiers', 'jetons', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:gameboard:routeboard']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
