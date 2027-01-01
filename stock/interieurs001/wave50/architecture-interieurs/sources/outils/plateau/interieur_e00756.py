"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00756'
SCENE='E00756'
ROW={'origin': 'E00756', 'entrance_id': '100756', 'model': 'Cite5', 'sx': '0.970555561', 'sy': '1.085052252', 'sz': '1.212068936', 'shell_width': '16.150044540', 'shell_depth': '12.411585907', 'ground_storey_height': '4.054840265', 'upper_storey_height': '3.374512503', 'storeys': '3', 'door_width': '2.193455568', 'door_height': '2.975213274', 'door_local_x': '0.000000000', 'threshold_x': '2474.090455017', 'threshold_z': '1464.018366699', 'outward_x': '0.530215267', 'outward_z': '-0.847863061'}
PROFILE=['Cercle des jeux de cloche', 'Cercle des jeux de cloche', 'occupants partagent jetons et formes', 'cercle_des_jeux_de_cloche', 'jetons', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:gameboard:bell']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
