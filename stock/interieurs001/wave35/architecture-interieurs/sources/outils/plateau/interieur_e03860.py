"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03860'
SCENE='E03860'
ROW={'origin': 'E03860', 'entrance_id': '103860', 'model': 'Cite3', 'sx': '0.759444433', 'sy': '1.156839371', 'sz': '1.075000057', 'shell_width': '12.637155360', 'shell_depth': '11.008000586', 'ground_storey_height': '4.154210180', 'upper_storey_height': '3.597770443', 'storeys': '3', 'door_width': '1.716344418', 'door_height': '3.172053555', 'door_local_x': '0.000000000', 'threshold_x': '3495.046572723', 'threshold_z': '2129.713419800', 'outward_x': '-0.304033066', 'outward_z': '0.952661480'}
PROFILE=['Cercle des peignes de famille', 'Cercle des peignes de famille', 'occupants partagent formes et souvenirs', 'cercle_des_peignes_de_famille', 'formes', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:comb:memorybox']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
