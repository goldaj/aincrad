"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e00590'
SCENE='E00590'
ROW={'origin': 'E00590', 'entrance_id': '100590', 'model': 'Cite9', 'sx': '0.876666683', 'sy': '0.999274194', 'sz': '0.998275844', 'shell_width': '14.587733607', 'shell_depth': '10.222344646', 'ground_storey_height': '3.734287664', 'upper_storey_height': '3.107742744', 'storeys': '3', 'door_width': '1.981266704', 'door_height': '2.740009841', 'door_local_x': '0.000000000', 'threshold_x': '1700.763829651', 'threshold_z': '1423.638393250', 'outward_x': '0.622924301', 'outward_z': '0.782282120'}
PROFILE=['Foyer des amateurs de jeux en bois', 'Jeux en bois', 'famille qui garde jeux de formes et figurines', 'bois_jeu', 'formes', 'réserve', 'pions', '736949', 'c2bd6e', '578277', 'dbdeaf', '755775', 'salon']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
