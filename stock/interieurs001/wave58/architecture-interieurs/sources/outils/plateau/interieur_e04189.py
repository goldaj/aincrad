"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04189'
SCENE='E04189'
ROW={'origin': 'E04189', 'entrance_id': '104189', 'model': 'Cite0', 'sx': '0.751666676', 'sy': '1.018113017', 'sz': '1.148275830', 'shell_width': '12.507733482', 'shell_depth': '11.758344496', 'ground_storey_height': '3.898354742', 'upper_storey_height': '3.166331483', 'storeys': '2', 'door_width': '1.698766687', 'door_height': '2.791665893', 'door_local_x': '0.000000000', 'threshold_x': '2134.579005432', 'threshold_z': '2188.276245728', 'outward_x': '-0.177084730', 'outward_z': '0.984195610'}
PROFILE=['Foyer des jardiniers de jardins de repos', 'Foyer des jardiniers de jardins de repos', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_jardins_de_repos', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:rake:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
