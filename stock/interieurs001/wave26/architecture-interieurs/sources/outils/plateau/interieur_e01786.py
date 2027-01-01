"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01786'
SCENE='E01786'
ROW={'origin': 'E01786', 'entrance_id': '101786', 'model': 'Cite5', 'sx': '0.897222230', 'sy': '1.068837285', 'sz': '0.941379295', 'shell_width': '14.929777901', 'shell_depth': '9.639723982', 'ground_storey_height': '3.994244934', 'upper_storey_height': '3.324083956', 'storeys': '3', 'door_width': '2.027722239', 'door_height': '2.930751836', 'door_local_x': '0.000000000', 'threshold_x': '2771.837494278', 'threshold_z': '1712.696156616', 'outward_x': '0.250548978', 'outward_z': '0.968103925'}
PROFILE=['Maison des souvenirs de marcheurs', 'Maison des souvenirs de marcheurs', 'occupants partagent carte et souvenirs', 'souvenirs_de_marcheurs', 'carte', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:routeboard:memorybox']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
