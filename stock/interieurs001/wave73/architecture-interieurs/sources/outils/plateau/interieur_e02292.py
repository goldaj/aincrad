"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02292'
SCENE='E02292'
ROW={'origin': 'E02292', 'entrance_id': '102292', 'model': 'Cite1', 'sx': '0.956111108', 'sy': '1.034701467', 'sz': '0.930172385', 'shell_width': '15.909688842', 'shell_depth': '9.524965225', 'ground_storey_height': '3.866679381', 'upper_storey_height': '3.217921561', 'storeys': '3', 'door_width': '2.160811105', 'door_height': '2.837151421', 'door_local_x': '0.000000000', 'threshold_x': '2967.903122101', 'threshold_z': '1803.853236084', 'outward_x': '-0.081242709', 'outward_z': '-0.996694347'}
PROFILE=['Remise des époussettes de panneaux de tissage', 'Remise des époussettes de panneaux de tissage', 'occupants partagent effets et formes', 'remise_des_époussettes_de_panneaux_de_tissage', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:weavepanel']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
