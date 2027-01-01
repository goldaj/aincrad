"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04081'
SCENE='E04081'
ROW={'origin': 'E04081', 'entrance_id': '104081', 'model': 'Cite6', 'sx': '0.701111111', 'sy': '1.012947559', 'sz': '0.991379306', 'shell_width': '11.666488895', 'shell_depth': '10.151724091', 'ground_storey_height': '4.083191612', 'upper_storey_height': '3.150266910', 'storeys': '2', 'door_width': '1.584511112', 'door_height': '2.777502208', 'door_local_x': '0.000000000', 'threshold_x': '1619.602003021', 'threshold_z': '2159.099127197', 'outward_x': '-0.281336712', 'outward_z': '-0.959609115'}
PROFILE=['Cercle des étoffes de teinture', 'Cercle des étoffes de teinture', 'occupants partagent textile et graphique', 'cercle_des_étoffes_de_teinture', 'textile', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:weavepanel:pigmenttray']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
