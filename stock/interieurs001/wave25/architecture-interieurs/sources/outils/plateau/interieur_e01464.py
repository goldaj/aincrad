"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01464'
SCENE='E01464'
ROW={'origin': 'E01464', 'entrance_id': '101464', 'model': 'Cite1', 'sx': '0.723888902', 'sy': '1.064717054', 'sz': '0.899137960', 'shell_width': '12.045511326', 'shell_depth': '9.207172706', 'ground_storey_height': '3.978847632', 'upper_storey_height': '3.311270039', 'storeys': '3', 'door_width': '1.635988918', 'door_height': '2.919454163', 'door_local_x': '0.000000000', 'threshold_x': '2577.638809814', 'threshold_z': '1650.611124878', 'outward_x': '0.073586321', 'outward_z': '0.997288852'}
PROFILE=['Salle des petites lectures publiques', 'Salle des petites lectures publiques', 'occupants partagent volumes et lettres', 'petites_lectures_publiques', 'volumes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bookrest:writingcase']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
