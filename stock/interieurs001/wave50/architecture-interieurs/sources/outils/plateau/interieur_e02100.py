"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02100'
SCENE='E02100'
ROW={'origin': 'E02100', 'entrance_id': '102100', 'model': 'Cite8', 'sx': '0.795000002', 'sy': '0.947214246', 'sz': '1.085344838', 'shell_width': '13.228800038', 'shell_depth': '11.113931145', 'ground_storey_height': '3.626883347', 'upper_storey_height': '2.945836304', 'storeys': '2', 'door_width': '1.796700005', 'door_height': '2.597261462', 'door_local_x': '0.000000000', 'threshold_x': '4389.661601257', 'threshold_z': '1778.887337036', 'outward_x': '-0.363251247', 'outward_z': '0.931691221'}
PROFILE=['Foyer des porteurs de repas', 'Foyer des porteurs de repas', 'occupants partagent formes et carte', 'foyer_des_porteurs_de_repas', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:breadboard:bridge']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
