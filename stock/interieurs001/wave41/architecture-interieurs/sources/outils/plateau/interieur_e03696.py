"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03696'
SCENE='E03696'
ROW={'origin': 'E03696', 'entrance_id': '103696', 'model': 'Cite2', 'sx': '0.933888877', 'sy': '1.038137197', 'sz': '1.262068946', 'shell_width': '15.539910914', 'shell_depth': '12.923586007', 'ground_storey_height': '4.184731043', 'upper_storey_height': '3.228606684', 'storeys': '2', 'door_width': '2.110588862', 'door_height': '2.846572196', 'door_local_x': '0.000000000', 'threshold_x': '4813.277218323', 'threshold_z': '2095.530651245', 'outward_x': '0.544346237', 'outward_z': '0.838860641'}
PROFILE=['Maison des préposés au courrier', 'Maison des préposés au courrier', 'occupants partagent lettres et carte', 'maison_des_préposés_au_courrier', 'lettres', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:quillstand:routeboard']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
