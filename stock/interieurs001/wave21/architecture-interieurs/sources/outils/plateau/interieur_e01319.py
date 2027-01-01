"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01319'
SCENE='E01319'
ROW={'origin': 'E01319', 'entrance_id': '101319', 'model': 'Cite6', 'sx': '1.422222249', 'sy': '0.931437135', 'sz': '1.144827595', 'shell_width': '23.665778219', 'shell_depth': '11.723034571', 'ground_storey_height': '3.754623090', 'upper_storey_height': '2.896769489', 'storeys': '2', 'door_width': '3.214222282', 'door_height': '2.554000623', 'door_local_x': '0.000000000', 'threshold_x': '3426.575809021', 'threshold_z': '1607.767861633', 'outward_x': '0.512792254', 'outward_z': '-0.858512728'}
PROFILE=['Salle des règles du jeu familial', 'Salle des règles du jeu familial', 'voisins enseignent jeux de plateau sans pari', 'regles_jeu_familial', 'jetons', 'effets', 'volumes', '574b41', '988776', '6f728a', 'e8e0d2', '463b33', 'counter:gameboard:slate']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
