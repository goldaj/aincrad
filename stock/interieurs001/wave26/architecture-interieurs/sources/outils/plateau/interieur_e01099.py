"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01099'
SCENE='E01099'
ROW={'origin': 'E01099', 'entrance_id': '101099', 'model': 'Cite1', 'sx': '0.711666658', 'sy': '0.976248264', 'sz': '0.926724165', 'shell_width': '11.842133185', 'shell_depth': '9.489655454', 'ground_storey_height': '3.648239764', 'upper_storey_height': '3.036132102', 'storeys': '3', 'door_width': '1.608366647', 'door_height': '2.676872741', 'door_local_x': '0.000000000', 'threshold_x': '1711.054994507', 'threshold_z': '1561.084289246', 'outward_x': '0.519519102', 'outward_z': '0.854458836'}
PROFILE=['Salle des copistes des chroniques familiales', 'Salle des copistes des chroniques familiales', 'occupants partagent lettres et souvenirs', 'copistes_des_chroniques_familiales', 'lettres', 'effets', 'souvenirs', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:writingcase:memorybox']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
