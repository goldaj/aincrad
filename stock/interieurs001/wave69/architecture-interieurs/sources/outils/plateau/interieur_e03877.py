"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03877'
SCENE='E03877'
ROW={'origin': 'E03877', 'entrance_id': '103877', 'model': 'Cite4', 'sx': '0.778888897', 'sy': '1.011351585', 'sz': '1.206034447', 'shell_width': '12.960711253', 'shell_depth': '12.349792742', 'ground_storey_height': '3.872465220', 'upper_storey_height': '3.145303431', 'storeys': '2', 'door_width': '1.760288908', 'door_height': '2.773126047', 'door_local_x': '0.000000000', 'threshold_x': '1385.839094849', 'threshold_z': '2121.184155273', 'outward_x': '0.419293622', 'outward_z': '-0.907850681'}
PROFILE=['Salle de jeux de toupie de cour', 'Salle de jeux de toupie de cour', 'occupants partagent jetons et herbier', 'salle_de_jeux_de_toupie_de_cour', 'jetons', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:top:gardenlabel']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
