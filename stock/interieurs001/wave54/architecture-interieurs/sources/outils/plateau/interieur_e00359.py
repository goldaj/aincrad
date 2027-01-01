"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00359'
SCENE='E00359'
ROW={'origin': 'E00359', 'entrance_id': '100359', 'model': 'Cite1', 'sx': '1.292777752', 'sy': '1.052404642', 'sz': '0.875862076', 'shell_width': '21.511821792', 'shell_depth': '8.968827655', 'ground_storey_height': '3.932836148', 'upper_storey_height': '3.272978437', 'storeys': '3', 'door_width': '2.921677719', 'door_height': '2.885693529', 'door_local_x': '0.000000000', 'threshold_x': '2086.333639526', 'threshold_z': '1353.648659058', 'outward_x': '-0.552228049', 'outward_z': '0.833693098'}
PROFILE=['Cercle des lecteurs de contes de voyage', 'Cercle des lecteurs de contes de voyage', 'occupants partagent lettres et carte', 'cercle_des_lecteurs_de_contes_de_voyage', 'lettres', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bookrest:bridge']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
