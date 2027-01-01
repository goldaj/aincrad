"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03096'
SCENE='E03096'
ROW={'origin': 'E03096', 'entrance_id': '103096', 'model': 'Cite2', 'sx': '1.338888920', 'sy': '0.983922064', 'sz': '1.162068913', 'shell_width': '22.279111634', 'shell_depth': '11.899585673', 'ground_storey_height': '3.966189841', 'upper_storey_height': '3.059997620', 'storeys': '2', 'door_width': '3.025888960', 'door_height': '2.697914300', 'door_local_x': '0.000000000', 'threshold_x': '1269.389025879', 'threshold_z': '1965.463461304', 'outward_x': '-0.074108487', 'outward_z': '0.997250185'}
PROFILE=['Foyer des fabricants de paniers de garde', 'Foyer des fabricants de paniers de garde', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_paniers_de_garde', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:braidframe:bookrest']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
