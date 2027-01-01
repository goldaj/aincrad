"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e02260'
SCENE='E02260'
ROW={'origin': 'E02260', 'entrance_id': '102260', 'model': 'Cite5', 'sx': '1.216666662', 'sy': '1.050102830', 'sz': '0.951724142', 'shell_width': '20.245333249', 'shell_depth': '9.745655212', 'ground_storey_height': '3.924234275', 'upper_storey_height': '3.265819801', 'storeys': '3', 'door_width': '2.749666655', 'door_height': '2.879381960', 'door_local_x': '0.000000000', 'threshold_x': '2540.861809082', 'threshold_z': '1799.254295349', 'outward_x': '-0.619368066', 'outward_z': '-0.785100757'}
PROFILE=['Maison des feuilles et carnets', 'Maison des feuilles et carnets', 'foyer conserve carnets de botanique et croquis', 'feuilles_carnets', 'herbier', 'effets', 'lettres', '594739', '9b826b', '8a815f', 'e3dac6', '44372c', 'lowcase:herbbox:slate']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
