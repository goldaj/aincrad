"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04427'
SCENE='E04427'
ROW={'origin': 'E04427', 'entrance_id': '104427', 'model': 'Cite4', 'sx': '0.718888902', 'sy': '1.038167119', 'sz': '0.998275874', 'shell_width': '11.962311329', 'shell_depth': '10.222344949', 'ground_storey_height': '3.975141899', 'upper_storey_height': '3.228699740', 'storeys': '2', 'door_width': '1.624688918', 'door_height': '2.846654240', 'door_local_x': '0.000000000', 'threshold_x': '2037.402220306', 'threshold_z': '2227.674598694', 'outward_x': '0.288029134', 'outward_z': '0.957621647'}
PROFILE=['Cercle des cartes et récits', 'Cercle des cartes et récits', 'occupants partagent volumes et carte', 'cercle_des_cartes_et_récits', 'volumes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:bookrest:routeboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
