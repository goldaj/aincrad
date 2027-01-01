"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01042'
SCENE='E01042'
ROW={'origin': 'E01042', 'entrance_id': '101042', 'model': 'Cite0', 'sx': '0.702777772', 'sy': '1.013156652', 'sz': '0.933620693', 'shell_width': '11.694222129', 'shell_depth': '9.560275899', 'ground_storey_height': '3.879376822', 'upper_storey_height': '3.150917189', 'storeys': '2', 'door_width': '1.588277765', 'door_height': '2.778075541', 'door_local_x': '0.000000000', 'threshold_x': '1768.145436554', 'threshold_z': '1548.167286377', 'outward_x': '0.511593059', 'outward_z': '0.859227875'}
PROFILE=['Cercle des lecteurs de chants', 'Cercle des lecteurs de chants', 'occupants partagent lettres et formes', 'cercle_des_lecteurs_de_chants', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:bookrest:bell']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
