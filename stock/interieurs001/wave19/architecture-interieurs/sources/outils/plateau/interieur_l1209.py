"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1209'
SCENE='L1209'
ROW={'origin': 'L1209', 'entrance_id': '301209', 'model': 'Logette1', 'sx': '1.588316441', 'sy': '1.111600041', 'sz': '1.517695189', 'shell_width': '14.815815758', 'shell_depth': '9.567550468', 'ground_storey_height': '4.500868568', 'upper_storey_height': '3.680507737', 'storeys': '2', 'door_width': '2.932032149', 'door_height': '3.198073319', 'door_local_x': '-4.776067537', 'threshold_x': '2736.143256694', 'threshold_z': '3639.266275248', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer des petits cadres peints', 'Foyer des petits cadres peints', 'artistes préparent cadres et motifs colorés', 'cadres_peints', 'graphique', 'effets', 'formes', '6a5546', 'ac9674', '627e78', 'e5dcc9', '554437', 'framed:moulding:pigmenttray']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
