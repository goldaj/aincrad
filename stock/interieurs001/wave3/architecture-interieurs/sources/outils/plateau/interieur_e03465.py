"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e03465'
SCENE='E03465'
ROW={'origin': 'E03465', 'entrance_id': '103465', 'model': 'Cite3', 'sx': '0.876666694', 'sy': '1.027133822', 'sz': '0.844827586', 'shell_width': '14.587733795', 'shell_depth': '8.651034483', 'ground_storey_height': '3.688437556', 'upper_storey_height': '3.194386188', 'storeys': '3', 'door_width': '1.981266729', 'door_height': '2.816400941', 'door_local_x': '0.000000000', 'threshold_x': '3032.181821289', 'threshold_z': '2039.176646118', 'outward_x': '-0.320943602', 'outward_z': '0.947098308'}
PROFILE=['Cercle des jeux de réflexion à deux', 'Réflexion à deux', 'amis qui jouent à des puzzles calmes', 'puzzles_dual', 'formes', 'assises', 'pions', '58433b', 'a38d6e', '4d6c80', 'e9dcc7', '8b6156', 'salon']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
