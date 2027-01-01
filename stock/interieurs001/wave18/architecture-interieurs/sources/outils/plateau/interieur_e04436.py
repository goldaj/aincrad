"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e04436'
SCENE='E04436'
ROW={'origin': 'E04436', 'entrance_id': '104436', 'model': 'Cite8', 'sx': '1.301111143', 'sy': '1.052584767', 'sz': '0.925862052', 'shell_width': '21.650489416', 'shell_depth': '9.480827415', 'ground_storey_height': '4.030347074', 'upper_storey_height': '3.273538626', 'storeys': '2', 'door_width': '2.940511183', 'door_height': '2.886187432', 'door_local_x': '0.000000000', 'threshold_x': '1570.631343231', 'threshold_z': '2219.504419250', 'outward_x': '0.413740099', 'outward_z': '-0.910395041'}
PROFILE=['Maison des petites mémoires', 'Maison des petites mémoires', 'familles conservent carnets et souvenirs', 'petites_memoires', 'souvenirs', 'effets', 'lettres', '594739', '9b826b', '65766c', 'e8e0d2', '44372c', 'chestdesk:memorybox:quillstand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
