"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00174'
SCENE='E00174'
ROW={'origin': 'E00174', 'entrance_id': '100174', 'model': 'Cite11', 'sx': '0.831111107', 'sy': '1.042008042', 'sz': '0.993103449', 'shell_width': '13.829688818', 'shell_depth': '10.169379316', 'ground_storey_height': '3.741850880', 'upper_storey_height': '3.240645012', 'storeys': '3', 'door_width': '1.878311102', 'door_height': '2.857186052', 'door_local_x': '0.000000000', 'threshold_x': '3460.487733612', 'threshold_z': '1285.783852844', 'outward_x': '-0.393781490', 'outward_z': '0.919204078'}
PROFILE=['Atelier des marques de stores', 'Atelier des marques de stores', 'occupants partagent formes et graphique', 'atelier_des_marques_de_stores', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:weavepanel:slate']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
