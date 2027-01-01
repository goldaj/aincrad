"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04993'
SCENE='E04993'
ROW={'origin': 'E04993', 'entrance_id': '104993', 'model': 'Cite7', 'sx': '1.285000008', 'sy': '1.112158895', 'sz': '0.824137931', 'shell_width': '21.382400136', 'shell_depth': '8.439172417', 'ground_storey_height': '3.993762590', 'upper_storey_height': '3.458814162', 'storeys': '3', 'door_width': '2.904100018', 'door_height': '3.049539689', 'door_local_x': '0.000000000', 'threshold_x': '4889.164591675', 'threshold_z': '2312.206296082', 'outward_x': '-0.669649274', 'outward_z': '-0.742677487'}
PROFILE=["Atelier des casiers d'échantillons", "Atelier des casiers d'échantillons", 'occupants partagent formes et graphique', "atelier_des_casiers_d'échantillons", 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:memorybox:tilemodel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
