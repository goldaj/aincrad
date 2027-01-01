"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03753'
SCENE='E03753'
ROW={'origin': 'E03753', 'entrance_id': '103753', 'model': 'Cite0', 'sx': '0.691666669', 'sy': '1.021575332', 'sz': '1.019827608', 'shell_width': '11.509333370', 'shell_depth': '10.443034707', 'ground_storey_height': '3.911611945', 'upper_storey_height': '3.177099282', 'storeys': '2', 'door_width': '1.563166672', 'door_height': '2.801159559', 'door_local_x': '0.000000000', 'threshold_x': '1030.167368958', 'threshold_z': '2107.301461792', 'outward_x': '0.007155789', 'outward_z': '0.999974397'}
PROFILE=['Atelier des supports de courrier', 'Atelier des supports de courrier', 'occupants partagent lettres et formes', 'atelier_des_supports_de_courrier', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:quillstand:writingcase']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
