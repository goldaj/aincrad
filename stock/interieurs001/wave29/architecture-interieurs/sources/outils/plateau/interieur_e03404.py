"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03404'
SCENE='E03404'
ROW={'origin': 'E03404', 'entrance_id': '103404', 'model': 'Cite4', 'sx': '0.788888877', 'sy': '1.051463842', 'sz': '1.070689658', 'shell_width': '13.127110906', 'shell_depth': '10.963862095', 'ground_storey_height': '4.026055053', 'upper_storey_height': '3.270052550', 'storeys': '2', 'door_width': '1.782888861', 'door_height': '2.883113856', 'door_local_x': '0.000000000', 'threshold_x': '4691.591431580', 'threshold_z': '2017.737056580', 'outward_x': '-0.488621235', 'outward_z': '-0.872496011'}
PROFILE=['Atelier des pièces de bois décoré', 'Atelier des pièces de bois décoré', 'occupants partagent formes et graphique', 'atelier_des_pièces_de_bois_décoré', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:moulding:tilemodel']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
