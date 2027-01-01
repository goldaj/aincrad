"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0289'
SCENE='L0289'
ROW={'origin': 'L0289', 'entrance_id': '300289', 'model': 'Logette2', 'sx': '1.308694142', 'sy': '0.943300009', 'sz': '1.244527185', 'shell_width': '12.207498955', 'shell_depth': '7.845499374', 'ground_storey_height': '3.819421736', 'upper_storey_height': '3.123266329', 'storeys': '3', 'door_width': '2.415849386', 'door_height': '2.713874125', 'door_local_x': '3.935243285', 'threshold_x': '2459.893554668', 'threshold_z': '4080.088839975', 'outward_x': '-0.382683071', 'outward_z': '0.923879682'}
PROFILE=['Foyer du goûter aux plantes', 'Foyer du goûter aux plantes', 'famille prépare petits repas et herbes', 'gouter_plantes', 'herbier', 'effets', 'tasses', '594739', '9b826b', '6d795e', 'e8e0d2', '44372c', 'counter:breadboard:herbbox']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
