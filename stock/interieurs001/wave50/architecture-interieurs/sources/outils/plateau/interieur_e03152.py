"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03152'
SCENE='E03152'
ROW={'origin': 'E03152', 'entrance_id': '103152', 'model': 'Cite2', 'sx': '0.829444418', 'sy': '1.034582615', 'sz': '1.099999982', 'shell_width': '13.801955112', 'shell_depth': '11.263999813', 'ground_storey_height': '4.170402521', 'upper_storey_height': '3.217551932', 'storeys': '2', 'door_width': '1.874544384', 'door_height': '2.836825530', 'door_local_x': '0.000000000', 'threshold_x': '1407.711920776', 'threshold_z': '1966.732213135', 'outward_x': '0.401628134', 'outward_z': '-0.915802840'}
PROFILE=['Cercle des lecteurs de pause', 'Cercle des lecteurs de pause', 'occupants partagent lettres et jetons', 'cercle_des_lecteurs_de_pause', 'lettres', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:bookrest:gameboard']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
