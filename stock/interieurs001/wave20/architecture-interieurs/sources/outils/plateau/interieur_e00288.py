"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e00288'
SCENE='E00288'
ROW={'origin': 'E00288', 'entrance_id': '100288', 'model': 'Cite6', 'sx': '0.906666677', 'sy': '0.935357153', 'sz': '1.018103427', 'shell_width': '15.086933513', 'shell_depth': '10.425379092', 'ground_storey_height': '3.770424685', 'upper_storey_height': '2.908960747', 'storeys': '2', 'door_width': '2.049066691', 'door_height': '2.564749315', 'door_local_x': '0.000000000', 'threshold_x': '3327.029710388', 'threshold_z': '1328.932072754', 'outward_x': '-0.406736646', 'outward_z': '0.913545457'}
PROFILE=['Salle des compagnons de lecture', 'Salle des compagnons de lecture', 'groupe de voyageurs tient livres et compte-rendus', 'compagnons_lecture', 'volumes', 'effets', 'lettres', '594739', '9b826b', '65766c', 'e3dac6', '44372c', 'lowcase:bookrest:memorybox']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
