"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00414'
SCENE='E00414'
ROW={'origin': 'E00414', 'entrance_id': '100414', 'model': 'Cite4', 'sx': '1.354444469', 'sy': '0.996828914', 'sz': '0.881896524', 'shell_width': '22.537955958', 'shell_depth': '9.030620407', 'ground_storey_height': '3.816857911', 'upper_storey_height': '3.100137922', 'storeys': '2', 'door_width': '3.061044499', 'door_height': '2.733304881', 'door_local_x': '0.000000000', 'threshold_x': '3295.065767059', 'threshold_z': '1371.250777283', 'outward_x': '-0.355270107', 'outward_z': '0.934763687'}
PROFILE=['Cercle des lecteurs de contes de cuisine de voyage', 'Cercle des lecteurs de contes de cuisine de voyage', 'occupants partagent lettres et formes', 'cercle_des_lecteurs_de_contes_de_cuisine_de_voyage', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:bookrest:breadboard']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
