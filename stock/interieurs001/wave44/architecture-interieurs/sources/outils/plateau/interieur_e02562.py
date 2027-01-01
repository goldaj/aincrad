"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02562'
SCENE='E02562'
ROW={'origin': 'E02562', 'entrance_id': '102562', 'model': 'Cite3', 'sx': '1.436666645', 'sy': '1.162721753', 'sz': '1.118103470', 'shell_width': '23.906132971', 'shell_depth': '11.449379529', 'ground_storey_height': '4.175333815', 'upper_storey_height': '3.616064652', 'storeys': '3', 'door_width': '3.246866617', 'door_height': '3.188183047', 'door_local_x': '0.000000000', 'threshold_x': '4096.392686157', 'threshold_z': '1864.713539429', 'outward_x': '-0.256289369', 'outward_z': '0.966600103'}
PROFILE=['Maison des clochettes de jeu', 'Maison des clochettes de jeu', 'occupants partagent jetons et formes', 'maison_des_clochettes_de_jeu', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:bell:gameboard']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
