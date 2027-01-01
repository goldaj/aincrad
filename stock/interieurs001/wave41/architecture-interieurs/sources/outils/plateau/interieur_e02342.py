"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02342'
SCENE='E02342'
ROW={'origin': 'E02342', 'entrance_id': '102342', 'model': 'Cite7', 'sx': '0.959999999', 'sy': '1.015649557', 'sz': '1.175862061', 'shell_width': '15.974399977', 'shell_depth': '12.040827506', 'ground_storey_height': '3.647197560', 'upper_storey_height': '3.158670123', 'storeys': '3', 'door_width': '2.169599997', 'door_height': '2.784911086', 'door_local_x': '0.000000000', 'threshold_x': '1926.478450012', 'threshold_z': '1813.240280457', 'outward_x': '0.662489298', 'outward_z': '-0.749071378'}
PROFILE=['Maison des copistes de chants', 'Maison des copistes de chants', 'occupants partagent lettres et formes', 'maison_des_copistes_de_chants', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:ledgeropen:quillstand']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
