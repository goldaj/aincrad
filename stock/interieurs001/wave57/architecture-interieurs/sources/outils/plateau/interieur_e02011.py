"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02011'
SCENE='E02011'
ROW={'origin': 'E02011', 'entrance_id': '102011', 'model': 'Cite7', 'sx': '1.271111112', 'sy': '1.089898109', 'sz': '1.008620732', 'shell_width': '21.151288910', 'shell_depth': '10.328276294', 'ground_storey_height': '3.913824111', 'upper_storey_height': '3.389583120', 'storeys': '3', 'door_width': '2.872711114', 'door_height': '2.988500616', 'door_local_x': '0.000000000', 'threshold_x': '2535.769535065', 'threshold_z': '1751.429152832', 'outward_x': '-0.094977068', 'outward_z': '-0.995479461'}
PROFILE=['Foyer des préparateurs de pains de voyage', 'Foyer des préparateurs de pains de voyage', 'occupants partagent formes et carte', 'foyer_des_préparateurs_de_pains_de_voyage', 'formes', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:breadboard:routeboard']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
