"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02112'
SCENE='E02112'
ROW={'origin': 'E02112', 'entrance_id': '102112', 'model': 'Cite7', 'sx': '1.407777725', 'sy': '1.032977223', 'sz': '1.171551681', 'shell_width': '23.425421346', 'shell_depth': '11.996689218', 'ground_storey_height': '3.709421209', 'upper_storey_height': '3.212559165', 'storeys': '3', 'door_width': '3.181577659', 'door_height': '2.832423547', 'door_local_x': '0.000000000', 'threshold_x': '2546.331768951', 'threshold_z': '1781.404725952', 'outward_x': '0.120310109', 'outward_z': '0.992736359'}
PROFILE=['Maison des lectures et herbiers', 'Maison des lectures et herbiers', 'couple conserve livres et feuilles', 'lectures_herbiers', 'herbier', 'effets', 'volumes', '594739', '9b826b', '6c8390', 'ded9ca', '44372c', 'shelf:herbariumopen:bookrest']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
