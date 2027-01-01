"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01241'
SCENE='E01241'
ROW={'origin': 'E01241', 'entrance_id': '101241', 'model': 'Cite9', 'sx': '1.436666673', 'sy': '0.980127394', 'sz': '0.964655160', 'shell_width': '23.906133446', 'shell_depth': '9.878068835', 'ground_storey_height': '3.662736072', 'upper_storey_height': '3.048196196', 'storeys': '3', 'door_width': '3.246866682', 'door_height': '2.687509315', 'door_local_x': '0.000000000', 'threshold_x': '4167.434078979', 'threshold_z': '1599.238984680', 'outward_x': '-0.485114900', 'outward_z': '0.874450418'}
PROFILE=['Maison des jardiniers amateurs de damier', 'Maison des jardiniers amateurs de damier', 'occupants partagent herbier et jetons', 'maison_des_jardiniers_amateurs_de_damier', 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:gameboard:planter']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
