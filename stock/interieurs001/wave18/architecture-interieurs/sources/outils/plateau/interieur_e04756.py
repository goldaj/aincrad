"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e04756'
SCENE='E04756'
ROW={'origin': 'E04756', 'entrance_id': '104756', 'model': 'Cite10', 'sx': '0.802222196', 'sy': '0.998301864', 'sz': '1.032758602', 'shell_width': '13.348977343', 'shell_depth': '10.575448079', 'ground_storey_height': '4.024154812', 'upper_storey_height': '3.104718796', 'storeys': '2', 'door_width': '1.813022163', 'door_height': '2.737343710', 'door_local_x': '0.000000000', 'threshold_x': '4357.454328003', 'threshold_z': '2280.365977478', 'outward_x': '-0.386871922', 'outward_z': '0.922133459'}
PROFILE=['Salle des règles du jeu de table', 'Salle des règles du jeu de table', 'amis apprennent règles de jeux sans pari', 'regles_de_table', 'volumes', 'effets', 'jetons', '574b41', '988776', '627e78', 'e9dfcf', '463b33', 'desk:slate:beadtray']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
