"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e04671'
SCENE='E04671'
ROW={'origin': 'E04671', 'entrance_id': '104671', 'model': 'Cite11', 'sx': '1.410555581', 'sy': '0.995558858', 'sz': '0.852586227', 'shell_width': '23.471644861', 'shell_depth': '8.730482967', 'ground_storey_height': '3.575051859', 'upper_storey_height': '3.096188048', 'storeys': '3', 'door_width': '3.187855612', 'door_height': '2.729822388', 'door_local_x': '0.000000000', 'threshold_x': '4987.196341858', 'threshold_z': '2265.396394653', 'outward_x': '0.695536696', 'outward_z': '0.718490574'}
PROFILE=['Maison des amateurs de couleurs harmonieuses', 'Couleurs harmonieuses', 'amateurs de formes et palettes ornementales', 'couleurs_hexagones', 'graphique', 'bancs', 'formes', '675046', 'b8a082', '896784', 'e8d7bb', '5f7983', 'galerie']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
