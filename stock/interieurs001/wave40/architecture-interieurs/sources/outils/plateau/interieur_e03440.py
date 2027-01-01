"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03440'
SCENE='E03440'
ROW={'origin': 'E03440', 'entrance_id': '103440', 'model': 'Cite0', 'sx': '1.139444473', 'sy': '1.016936660', 'sz': '0.964655183', 'shell_width': '18.960356039', 'shell_depth': '9.878069075', 'ground_storey_height': '3.893850470', 'upper_storey_height': '3.162673012', 'storeys': '2', 'door_width': '2.575144510', 'door_height': '2.788440321', 'door_local_x': '0.000000000', 'threshold_x': '3237.584138794', 'threshold_z': '2024.696206055', 'outward_x': '0.264041383', 'outward_z': '-0.964511352'}
PROFILE=['Atelier des moules à rosaces', 'Atelier des moules à rosaces', 'occupants partagent graphique et formes', 'atelier_des_moules_à_rosaces', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:moulding:tilemodel']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
