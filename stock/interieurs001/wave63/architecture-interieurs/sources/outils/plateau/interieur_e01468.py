"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01468'
SCENE='E01468'
ROW={'origin': 'E01468', 'entrance_id': '101468', 'model': 'Cite8', 'sx': '0.918888866', 'sy': '0.987884462', 'sz': '0.876724143', 'shell_width': '15.290310726', 'shell_depth': '8.977655223', 'ground_storey_height': '3.782609605', 'upper_storey_height': '3.072320676', 'storeys': '2', 'door_width': '2.076688837', 'door_height': '2.708779194', 'door_local_x': '0.000000000', 'threshold_x': '3665.446847229', 'threshold_z': '1642.879824524', 'outward_x': '0.449318995', 'outward_z': '-0.893371390'}
PROFILE=['Maison des copistes de récits de métiers de voyage', 'Maison des copistes de récits de métiers de voyage', 'occupants partagent lettres et carte', 'maison_des_copistes_de_récits_de_métiers_de_voyage', 'lettres', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:writingcase:bridge']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
