"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00438'
SCENE='E00438'
ROW={'origin': 'E00438', 'entrance_id': '100438', 'model': 'Cite4', 'sx': '0.966111131', 'sy': '1.094554424', 'sz': '1.137931064', 'shell_width': '16.076089220', 'shell_depth': '11.652414099', 'ground_storey_height': '4.191048891', 'upper_storey_height': '3.404064260', 'storeys': '2', 'door_width': '2.183411156', 'door_height': '3.001268231', 'door_local_x': '0.000000000', 'threshold_x': '3480.904831848', 'threshold_z': '1369.701062622', 'outward_x': '0.605016081', 'outward_z': '-0.796213252'}
PROFILE=['Atelier des dessins de garde-corps', 'Atelier des dessins de garde-corps', 'occupants partagent formes et graphique', 'atelier_des_dessins_de_garde-corps', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:modelarch:slate']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
