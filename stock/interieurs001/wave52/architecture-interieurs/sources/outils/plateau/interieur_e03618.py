"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03618'
SCENE='E03618'
ROW={'origin': 'E03618', 'entrance_id': '103618', 'model': 'Cite9', 'sx': '1.206111134', 'sy': '0.980457306', 'sz': '0.939655174', 'shell_width': '20.069689270', 'shell_depth': '9.622068981', 'ground_storey_height': '3.663968952', 'upper_storey_height': '3.049222221', 'storeys': '3', 'door_width': '2.725811163', 'door_height': '2.688413933', 'door_local_x': '0.000000000', 'threshold_x': '892.170408020', 'threshold_z': '2076.581302490', 'outward_x': '0.542588165', 'outward_z': '0.839998859'}
PROFILE=['Maison des gardiens de tapisseries', 'Maison des gardiens de tapisseries', 'occupants partagent formes et lettres', 'maison_des_gardiens_de_tapisseries', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:duster']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
