"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01992'
SCENE='E01992'
ROW={'origin': 'E01992', 'entrance_id': '101992', 'model': 'Cite5', 'sx': '1.002777769', 'sy': '1.108892679', 'sz': '1.113793141', 'shell_width': '16.686222084', 'shell_depth': '11.405241763', 'ground_storey_height': '4.143931942', 'upper_storey_height': '3.448656232', 'storeys': '3', 'door_width': '2.266277759', 'door_height': '3.040583726', 'door_local_x': '0.000000000', 'threshold_x': '1214.103413086', 'threshold_z': '1749.101934814', 'outward_x': '-0.506184290', 'outward_z': '-0.862425338'}
PROFILE=['Atelier des jouets de place', 'Atelier des jouets de place', 'occupants partagent jetons et carte', 'atelier_des_jouets_de_place', 'jetons', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:top:bridge']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
