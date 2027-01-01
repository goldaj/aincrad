"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03244'
SCENE='E03244'
ROW={'origin': 'E03244', 'entrance_id': '103244', 'model': 'Cite7', 'sx': '1.238888835', 'sy': '0.990156651', 'sz': '0.922413814', 'shell_width': '20.615110220', 'shell_depth': '9.445517460', 'ground_storey_height': '3.555652532', 'upper_storey_height': '3.079387183', 'storeys': '3', 'door_width': '2.799888768', 'door_height': '2.715009536', 'door_local_x': '0.000000000', 'threshold_x': '3852.160446091', 'threshold_z': '1984.565563660', 'outward_x': '0.222399399', 'outward_z': '-0.974955644'}
PROFILE=['Cercle des joueurs de lecture', 'Cercle des joueurs de lecture', 'occupants partagent jetons et lettres', 'cercle_des_joueurs_de_lecture', 'jetons', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:gameboard:bookrest']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
