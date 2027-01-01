"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03458'
SCENE='E03458'
ROW={'origin': 'E03458', 'entrance_id': '103458', 'model': 'Cite4', 'sx': '0.733888913', 'sy': '1.058890700', 'sz': '0.967241399', 'shell_width': '12.211911516', 'shell_depth': '9.904551929', 'ground_storey_height': '4.054492492', 'upper_storey_height': '3.293150078', 'storeys': '2', 'door_width': '1.658588944', 'door_height': '2.903478300', 'door_local_x': '0.000000000', 'threshold_x': '3189.958444061', 'threshold_z': '2038.881763916', 'outward_x': '-0.244630510', 'outward_z': '0.969616374'}
PROFILE=['Atelier des cadres de rubans', 'Atelier des cadres de rubans', 'occupants partagent textile et souvenirs', 'atelier_des_cadres_de_rubans', 'textile', 'effets', 'souvenirs', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:memorybox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
