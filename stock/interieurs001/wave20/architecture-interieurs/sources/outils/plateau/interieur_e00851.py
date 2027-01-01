"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e00851'
SCENE='E00851'
ROW={'origin': 'E00851', 'entrance_id': '100851', 'model': 'Cite6', 'sx': '1.200555554', 'sy': '1.036120772', 'sz': '1.051724122', 'shell_width': '19.977244420', 'shell_depth': '10.769655008', 'ground_storey_height': '4.176602833', 'upper_storey_height': '3.222335602', 'storeys': '2', 'door_width': '2.713255552', 'door_height': '2.841043158', 'door_local_x': '0.000000000', 'threshold_x': '3794.540109863', 'threshold_z': '1499.991021423', 'outward_x': '-0.601675609', 'outward_z': '0.798740547'}
PROFILE=['Bureau des lettres d accueil', 'Bureau des lettres d accueil', 'voisins tiennent correspondance de bienvenue', 'lettres_accueil', 'lettres', 'effets', 'volumes', '594739', '9b826b', '8a815f', 'e3dac6', '44372c', 'steppedbench:quillstand:bookrest']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
