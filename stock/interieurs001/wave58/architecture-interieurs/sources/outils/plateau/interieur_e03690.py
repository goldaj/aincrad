"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03690'
SCENE='E03690'
ROW={'origin': 'E03690', 'entrance_id': '103690', 'model': 'Cite0', 'sx': '0.836111110', 'sy': '0.961868227', 'sz': '1.241379346', 'shell_width': '13.912888865', 'shell_depth': '12.711724500', 'ground_storey_height': '3.682993439', 'upper_storey_height': '2.991410185', 'storeys': '2', 'door_width': '1.889611108', 'door_height': '2.637442677', 'door_local_x': '0.000000000', 'threshold_x': '4419.030324249', 'threshold_z': '2082.889495239', 'outward_x': '0.398108754', 'outward_z': '-0.917338226'}
PROFILE=['Foyer des herboristes des fenêtres', 'Foyer des herboristes des fenêtres', 'occupants partagent herbier et formes', 'foyer_des_herboristes_des_fenêtres', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:herbbox:rake']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
