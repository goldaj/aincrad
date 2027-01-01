"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02979'
SCENE='E02979'
ROW={'origin': 'E02979', 'entrance_id': '102979', 'model': 'Cite8', 'sx': '1.193888940', 'sy': '0.989585817', 'sz': '0.920689658', 'shell_width': '19.866311963', 'shell_depth': '9.427862103', 'ground_storey_height': '3.789124093', 'upper_storey_height': '3.077611890', 'storeys': '2', 'door_width': '2.698189005', 'door_height': '2.713444310', 'door_local_x': '0.000000000', 'threshold_x': '4053.915660095', 'threshold_z': '1942.008161316', 'outward_x': '-0.285186529', 'outward_z': '0.958472036'}
PROFILE=['Foyer des fabricants de cadres tressés', 'Foyer des fabricants de cadres tressés', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_cadres_tressés', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:braidframe:bookrest']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
