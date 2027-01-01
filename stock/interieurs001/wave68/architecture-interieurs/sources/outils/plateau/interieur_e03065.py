"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03065'
SCENE='E03065'
ROW={'origin': 'E03065', 'entrance_id': '103065', 'model': 'Cite3', 'sx': '1.228888904', 'sy': '1.150932074', 'sz': '1.110344798', 'shell_width': '20.448711365', 'shell_depth': '11.369930733', 'ground_storey_height': '4.132997076', 'upper_storey_height': '3.579398749', 'storeys': '3', 'door_width': '2.777288923', 'door_height': '3.155855746', 'door_local_x': '0.000000000', 'threshold_x': '2606.318114014', 'threshold_z': '1949.039317932', 'outward_x': '-0.582548629', 'outward_z': '-0.812795851'}
PROFILE=['Foyer des végétaux de balcon en caisses', 'Foyer des végétaux de balcon en caisses', 'occupants partagent herbier et formes', 'foyer_des_végétaux_de_balcon_en_caisses', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:bookrest']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
