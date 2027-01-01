"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1409'
SCENE='L1409'
ROW={'origin': 'L1409', 'entrance_id': '301409', 'model': 'Logette0', 'sx': '1.135703564', 'sy': '0.995599985', 'sz': '1.216986299', 'shell_width': '10.593842842', 'shell_depth': '7.671881626', 'ground_storey_height': '4.031184340', 'upper_storey_height': '3.296431551', 'storeys': '3', 'door_width': '2.096508779', 'door_height': '2.864341157', 'door_local_x': '0.000000000', 'threshold_x': '2644.978516954', 'threshold_z': '3677.434078718', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des fils de couture rangés', 'Logette des fils de couture rangés', 'couturière conserve gabarits et fils', 'sewing_thread_stock', 'textile', 'effets', 'cordes', '63503c', 'a48764', '6d795e', 'e8e0d2', '504033', 'shelf:sewingbox:measure']
INDEX=17
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
