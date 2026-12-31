"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1293'
SCENE='L1293'
ROW={'origin': 'L1293', 'entrance_id': '301293', 'model': 'Logette1', 'sx': '1.542458743', 'sy': '1.063099980', 'sz': '1.487287471', 'shell_width': '14.388055150', 'shell_depth': '9.375860219', 'ground_storey_height': '4.304491820', 'upper_storey_height': '3.519924035', 'storeys': '2', 'door_width': '2.847378839', 'door_height': '3.058538643', 'door_local_x': '-4.638173439', 'threshold_x': '3181.908652014', 'threshold_z': '4019.235937406', 'outward_x': '-0.987700847', 'outward_z': '-0.156355483'}
PROFILE=['Foyer des objets de rangement', 'Foyer des objets de rangement', 'habitants trient affaires et liens', 'domestic_organizer', 'boites', 'effets', 'cordes', '63503c', 'a48764', '8b6656', 'e8e0d2', '504033', 'shelf:memorybox:rings']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
