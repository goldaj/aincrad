"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03281'
SCENE='E03281'
ROW={'origin': 'E03281', 'entrance_id': '103281', 'model': 'Cite6', 'sx': '1.313333358', 'sy': '1.010820508', 'sz': '1.131896543', 'shell_width': '21.853867071', 'shell_depth': '11.590620602', 'ground_storey_height': '4.074617468', 'upper_storey_height': '3.143651780', 'storeys': '2', 'door_width': '2.968133388', 'door_height': '2.771669833', 'door_local_x': '0.000000000', 'threshold_x': '882.860629578', 'threshold_z': '2001.493348083', 'outward_x': '0.538476687', 'outward_z': '0.842640409'}
PROFILE=['Maison des lettres d apprentis', 'Maison des lettres d apprentis', 'occupants partagent lettres et volumes', 'lettres_d_apprentis', 'lettres', 'effets', 'volumes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:quillstand:ledgeropen']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
