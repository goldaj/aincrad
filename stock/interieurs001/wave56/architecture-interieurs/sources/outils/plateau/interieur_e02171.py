"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02171'
SCENE='E02171'
ROW={'origin': 'E02171', 'entrance_id': '102171', 'model': 'Cite5', 'sx': '0.740555555', 'sy': '1.108945251', 'sz': '0.894827614', 'shell_width': '12.322844435', 'shell_depth': '9.163034772', 'ground_storey_height': '4.144128401', 'upper_storey_height': '3.448819729', 'storeys': '3', 'door_width': '1.673655554', 'door_height': '3.040727877', 'door_local_x': '0.000000000', 'threshold_x': '2413.119802418', 'threshold_z': '1781.562449341', 'outward_x': '-0.041526891', 'outward_z': '-0.999137387'}
PROFILE=['Bureau des pesées des pigments de façade', 'Bureau des pesées des pigments de façade', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_pigments_de_façade', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:scale:tilemodel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
