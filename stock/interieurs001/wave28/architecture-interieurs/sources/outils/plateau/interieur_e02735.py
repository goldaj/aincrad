"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02735'
SCENE='E02735'
ROW={'origin': 'E02735', 'entrance_id': '102735', 'model': 'Cite3', 'sx': '0.775000019', 'sy': '1.021083951', 'sz': '1.112068966', 'shell_width': '12.896000309', 'shell_depth': '11.387586207', 'ground_storey_height': '3.666712468', 'upper_storey_height': '3.175571088', 'storeys': '3', 'door_width': '1.751500042', 'door_height': '2.799812194', 'door_local_x': '0.000000000', 'threshold_x': '1581.912169495', 'threshold_z': '1884.629737854', 'outward_x': '-0.487859660', 'outward_z': '-0.872922077'}
PROFILE=['Atelier des dessins en ardoise', 'Atelier des dessins en ardoise', 'occupants partagent graphique et formes', 'atelier_des_dessins_en_ardoise', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:slate:quillstand']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
