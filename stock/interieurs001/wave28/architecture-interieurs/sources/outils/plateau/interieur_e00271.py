"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00271'
SCENE='E00271'
ROW={'origin': 'E00271', 'entrance_id': '100271', 'model': 'Cite8', 'sx': '1.238333378', 'sy': '0.991826534', 'sz': '1.124999950', 'shell_width': '20.605867417', 'shell_depth': '11.519999493', 'ground_storey_height': '3.797703800', 'upper_storey_height': '3.084580522', 'storeys': '2', 'door_width': '2.798633435', 'door_height': '2.719588357', 'door_local_x': '0.000000000', 'threshold_x': '2706.723735657', 'threshold_z': '1313.527280884', 'outward_x': '0.351351463', 'outward_z': '-0.936243638'}
PROFILE=['Cercle des lecteurs à la bougie', 'Cercle des lecteurs à la bougie', 'occupants partagent volumes et lettres', 'cercle_des_lecteurs_à_la_bougie', 'volumes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bookrest:candlestand']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
