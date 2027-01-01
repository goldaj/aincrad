"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03864'
SCENE='E03864'
ROW={'origin': 'E03864', 'entrance_id': '103864', 'model': 'Cite2', 'sx': '1.444444410', 'sy': '0.939908266', 'sz': '1.074137954', 'shell_width': '24.035554980', 'shell_depth': '10.999172649', 'ground_storey_height': '3.788770221', 'upper_storey_height': '2.923114707', 'storeys': '2', 'door_width': '3.264444366', 'door_height': '2.577228466', 'door_local_x': '0.000000000', 'threshold_x': '1916.704942780', 'threshold_z': '2130.258040161', 'outward_x': '0.331831869', 'outward_z': '0.943338545'}
PROFILE=['Maison des soigneurs de tentures anciennes', 'Maison des soigneurs de tentures anciennes', 'occupants partagent formes et lettres', 'maison_des_soigneurs_de_tentures_anciennes', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:loom:duster']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
