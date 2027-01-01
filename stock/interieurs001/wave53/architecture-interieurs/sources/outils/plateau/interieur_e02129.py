"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02129'
SCENE='E02129'
ROW={'origin': 'E02129', 'entrance_id': '102129', 'model': 'Cite3', 'sx': '0.885555545', 'sy': '1.054614782', 'sz': '1.078448280', 'shell_width': '14.735644266', 'shell_depth': '11.043310388', 'ground_storey_height': '3.787121683', 'upper_storey_height': '3.279851973', 'storeys': '3', 'door_width': '2.001355531', 'door_height': '2.891753733', 'door_local_x': '0.000000000', 'threshold_x': '3691.671304626', 'threshold_z': '1773.540774536', 'outward_x': '0.416756829', 'outward_z': '-0.909018012'}
PROFILE=['Maison des copistes de chansons', 'Maison des copistes de chansons', 'occupants partagent lettres et graphique', 'maison_des_copistes_de_chansons', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:slate']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
