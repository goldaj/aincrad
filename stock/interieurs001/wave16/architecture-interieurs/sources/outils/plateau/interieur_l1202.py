"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l1202'
SCENE='L1202'
ROW={'origin': 'L1202', 'entrance_id': '301202', 'model': 'Logette5', 'sx': '1.579449058', 'sy': '0.985599995', 'sz': '1.529519200', 'shell_width': '14.733100809', 'shell_depth': '9.642089039', 'ground_storey_height': '3.990694378', 'upper_storey_height': '3.263321582', 'storeys': '2', 'door_width': '2.915662960', 'door_height': '2.835571185', 'door_local_x': '4.749403316', 'threshold_x': '2950.610705776', 'threshold_z': '3669.668944070', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des petites reliures', 'Logette des petites reliures', 'artisan de cahiers et attaches', 'notebook_maker', 'volumes', 'effets', 'cordes', '594739', '9b826b', '65766c', 'e9dfcf', '44372c', 'framed:bookrest:clasp']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
