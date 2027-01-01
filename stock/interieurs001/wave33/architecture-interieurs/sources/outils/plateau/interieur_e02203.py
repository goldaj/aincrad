"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02203'
SCENE='E02203'
ROW={'origin': 'E02203', 'entrance_id': '102203', 'model': 'Cite4', 'sx': '1.264444464', 'sy': '1.047917247', 'sz': '0.971551712', 'shell_width': '21.040355880', 'shell_depth': '9.948689533', 'ground_storey_height': '4.012475138', 'upper_storey_height': '3.259022638', 'storeys': '2', 'door_width': '2.857644489', 'door_height': '2.873389091', 'door_local_x': '0.000000000', 'threshold_x': '1423.723565979', 'threshold_z': '1795.324903564', 'outward_x': '-0.684801514', 'outward_z': '0.728729639'}
PROFILE=['Salle des lectures de recettes', 'Salle des lectures de recettes', 'occupants partagent tasses et volumes', 'salle_des_lectures_de_recettes', 'tasses', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:breadboard:bookrest']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
