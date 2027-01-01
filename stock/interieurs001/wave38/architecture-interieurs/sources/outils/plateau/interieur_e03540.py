"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03540'
SCENE='E03540'
ROW={'origin': 'E03540', 'entrance_id': '103540', 'model': 'Cite11', 'sx': '0.721666680', 'sy': '0.999199092', 'sz': '1.263793114', 'shell_width': '12.008533550', 'shell_depth': '12.941241488', 'ground_storey_height': '3.588123941', 'upper_storey_height': '3.107509177', 'storeys': '3', 'door_width': '1.630966696', 'door_height': '2.739803911', 'door_local_x': '0.000000000', 'threshold_x': '4148.688390808', 'threshold_z': '2045.731046753', 'outward_x': '0.291870939', 'outward_z': '-0.956457712'}
PROFILE=['Maison des lectures aux lanternes', 'Maison des lectures aux lanternes', 'occupants partagent volumes et formes', 'maison_des_lectures_aux_lanternes', 'volumes', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:candlestand:bell']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
