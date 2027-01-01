"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04723'
SCENE='E04723'
ROW={'origin': 'E04723', 'entrance_id': '104723', 'model': 'Cite10', 'sx': '1.273888876', 'sy': '1.018862128', 'sz': '0.899999990', 'shell_width': '21.197510890', 'shell_depth': '9.215999896', 'ground_storey_height': '4.107033239', 'upper_storey_height': '3.168661219', 'storeys': '2', 'door_width': '2.878988859', 'door_height': '2.793719956', 'door_local_x': '0.000000000', 'threshold_x': '4054.345161362', 'threshold_z': '2274.143002319', 'outward_x': '-0.257132795', 'outward_z': '0.966376079'}
PROFILE=['Salle des jeux et maquettes', 'Salle des jeux et maquettes', 'apprentis assemblent modèles et jeux sans pari', 'jeux_maquettes', 'maquette', 'effets', 'jetons', '63503c', 'a48764', '6d795e', 'e5dcc9', '504033', 'lowcase:modelarch:gameboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
