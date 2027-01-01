"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0551'
SCENE='L0551'
ROW={'origin': 'L0551', 'entrance_id': '300551', 'model': 'Logette1', 'sx': '1.076882023', 'sy': '1.007799983', 'sz': '1.113690115', 'shell_width': '10.045155511', 'shell_depth': '7.020702486', 'ground_storey_height': '4.080582131', 'upper_storey_height': '3.336825744', 'storeys': '2', 'door_width': '1.987924215', 'door_height': '2.899440551', 'door_local_x': '-3.238184243', 'threshold_x': '2447.835485433', 'threshold_z': '3715.684898839', 'outward_x': '0.923879557', 'outward_z': '0.382683373'}
PROFILE=['Foyer du petit lecteur du matin', 'Foyer du petit lecteur du matin', 'famille échange notes de lecture', 'morning_reader', 'volumes', 'effets', 'lettres', '594739', '9b826b', '8b6656', 'e9dfcf', '44372c', 'desk:bookrest:quillstand']
INDEX=14
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
