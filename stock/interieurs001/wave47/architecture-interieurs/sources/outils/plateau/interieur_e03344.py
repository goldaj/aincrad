"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03344'
SCENE='E03344'
ROW={'origin': 'E03344', 'entrance_id': '103344', 'model': 'Cite10', 'sx': '1.181666720', 'sy': '1.038034916', 'sz': '0.951724140', 'shell_width': '19.662934228', 'shell_depth': '9.745655194', 'ground_storey_height': '4.184318746', 'upper_storey_height': '3.228288589', 'storeys': '2', 'door_width': '2.670566788', 'door_height': '2.846291739', 'door_local_x': '0.000000000', 'threshold_x': '1439.772391357', 'threshold_z': '2005.879887085', 'outward_x': '0.425305468', 'outward_z': '-0.905049865'}
PROFILE=['Maison des balayeurs de places', 'Maison des balayeurs de places', 'occupants partagent formes et carte', 'maison_des_balayeurs_de_places', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:duster:bridge']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
