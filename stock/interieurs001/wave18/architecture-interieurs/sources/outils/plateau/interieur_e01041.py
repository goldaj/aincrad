"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e01041'
SCENE='E01041'
ROW={'origin': 'E01041', 'entrance_id': '101041', 'model': 'Cite9', 'sx': '0.798333351', 'sy': '1.080754995', 'sz': '1.000862066', 'shell_width': '13.284266965', 'shell_depth': '10.248827553', 'ground_storey_height': '4.038781418', 'upper_storey_height': '3.361148036', 'storeys': '3', 'door_width': '1.804233374', 'door_height': '2.963430197', 'door_local_x': '0.000000000', 'threshold_x': '1863.491609497', 'threshold_z': '1548.073083191', 'outward_x': '0.511593038', 'outward_z': '0.859227888'}
PROFILE=['Foyer des copistes de chants', 'Foyer des copistes de chants', 'voisins notent textes originaux de chant', 'copistes_chants', 'lettres', 'effets', 'volumes', '574b41', '988776', '627e78', 'e9dfcf', '463b33', 'chestdesk:quillstand:bookrest']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
