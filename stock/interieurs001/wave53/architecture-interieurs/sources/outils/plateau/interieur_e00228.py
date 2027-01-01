"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00228'
SCENE='E00228'
ROW={'origin': 'E00228', 'entrance_id': '100228', 'model': 'Cite8', 'sx': '1.317222204', 'sy': '1.091952443', 'sz': '0.908620682', 'shell_width': '21.918577471', 'shell_depth': '9.304275788', 'ground_storey_height': '4.181085905', 'upper_storey_height': '3.395972098', 'storeys': '2', 'door_width': '2.976922181', 'door_height': '2.994133599', 'door_local_x': '0.000000000', 'threshold_x': '3007.648791504', 'threshold_z': '1306.723102112', 'outward_x': '0.590887328', 'outward_z': '0.806754092'}
PROFILE=['Maison des vendeurs de carnets de jardin', 'Maison des vendeurs de carnets de jardin', 'occupants partagent lettres et herbier', 'maison_des_vendeurs_de_carnets_de_jardin', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bookrest:planter']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
