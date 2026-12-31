"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e01082'
SCENE='E01082'
ROW={'origin': 'E01082', 'entrance_id': '101082', 'model': 'Cite1', 'sx': '1.298888844', 'sy': '1.074077368', 'sz': '0.949137910', 'shell_width': '21.613510366', 'shell_depth': '9.719172194', 'ground_storey_height': '4.013827123', 'upper_storey_height': '3.340380614', 'storeys': '3', 'door_width': '2.935488788', 'door_height': '2.945120142', 'door_local_x': '0.000000000', 'threshold_x': '1592.452170258', 'threshold_z': '1549.671432800', 'outward_x': '-0.513990469', 'outward_z': '-0.857795895'}
PROFILE=['Maison des jeux de mémoire tactile', 'Mémoire tactile', 'amateurs de pièces de formes distinctes', 'memoire_casiers', 'formes', 'tables', 'boites', '534a3d', 'aa956f', '827093', 'e6dcc0', '667d67', 'salon']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
