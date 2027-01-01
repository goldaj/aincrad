"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00572'
SCENE='E00572'
ROW={'origin': 'E00572', 'entrance_id': '100572', 'model': 'Cite1', 'sx': '0.704444430', 'sy': '1.078899741', 'sz': '1.073275843', 'shell_width': '11.721955317', 'shell_depth': '10.990344630', 'ground_storey_height': '4.031848333', 'upper_storey_height': '3.355378195', 'storeys': '3', 'door_width': '1.592044412', 'door_height': '2.958343090', 'door_local_x': '0.000000000', 'threshold_x': '2730.363975525', 'threshold_z': '1410.393154907', 'outward_x': '-0.516084947', 'outward_z': '-0.856537406'}
PROFILE=['Atelier des liens de sacoches', 'Atelier des liens de sacoches', 'occupants partagent formes et lettres', 'atelier_des_liens_de_sacoches', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:braidframe:memorybox']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
