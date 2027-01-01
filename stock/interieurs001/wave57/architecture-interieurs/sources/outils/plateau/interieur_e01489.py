"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01489'
SCENE='E01489'
ROW={'origin': 'E01489', 'entrance_id': '101489', 'model': 'Cite1', 'sx': '1.408888932', 'sy': '1.122690916', 'sz': '0.900862063', 'shell_width': '23.443911826', 'shell_depth': '9.224827527', 'ground_storey_height': '4.195495953', 'upper_storey_height': '3.491568749', 'storeys': '3', 'door_width': '3.184088986', 'door_height': '3.078418492', 'door_local_x': '0.000000000', 'threshold_x': '2225.549993610', 'threshold_z': '1655.993923340', 'outward_x': '0.060700117', 'outward_z': '0.998156048'}
PROFILE=['Bureau des pesées des pièces de mosaïque', 'Bureau des pesées des pièces de mosaïque', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_pièces_de_mosaïque', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:scale:tilemodel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
