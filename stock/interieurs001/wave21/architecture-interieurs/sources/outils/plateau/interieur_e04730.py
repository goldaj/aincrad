"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04730'
SCENE='E04730'
ROW={'origin': 'E04730', 'entrance_id': '104730', 'model': 'Cite6', 'sx': '0.774999996', 'sy': '0.955046356', 'sz': '0.855172411', 'shell_width': '12.895999928', 'shell_depth': '8.756965489', 'ground_storey_height': '3.849791860', 'upper_storey_height': '2.970194166', 'storeys': '2', 'door_width': '1.751499990', 'door_height': '2.618737107', 'door_local_x': '0.000000000', 'threshold_x': '2951.441287918', 'threshold_z': '2274.937610474', 'outward_x': '-0.292037881', 'outward_z': '0.956406752'}
PROFILE=['Atelier des carnets de tissu', 'Atelier des carnets de tissu', 'habitants classent échantillons et notes', 'carnets_tissu', 'textile', 'effets', 'lettres', '63503c', 'a48764', '8a815f', 'e5dcc9', '504033', 'lowcase:weavepanel:writingcase']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
