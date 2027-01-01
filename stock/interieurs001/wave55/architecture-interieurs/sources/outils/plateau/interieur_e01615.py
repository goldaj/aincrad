"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01615'
SCENE='E01615'
ROW={'origin': 'E01615', 'entrance_id': '101615', 'model': 'Cite1', 'sx': '0.755555552', 'sy': '1.024976373', 'sz': '0.981034497', 'shell_width': '12.572444381', 'shell_depth': '10.045793251', 'ground_storey_height': '3.830336705', 'upper_storey_height': '3.187676519', 'storeys': '3', 'door_width': '1.707555547', 'door_height': '2.810485214', 'door_local_x': '0.000000000', 'threshold_x': '2990.033441467', 'threshold_z': '1681.841163025', 'outward_x': '-0.503019943', 'outward_z': '0.864274804'}
PROFILE=['Maison des copistes de récits de métiers', 'Maison des copistes de récits de métiers', 'occupants partagent lettres et graphique', 'maison_des_copistes_de_récits_de_métiers', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:writingcase:slate']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
