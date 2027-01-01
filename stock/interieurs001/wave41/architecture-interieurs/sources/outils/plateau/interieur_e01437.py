"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01437'
SCENE='E01437'
ROW={'origin': 'E01437', 'entrance_id': '101437', 'model': 'Cite10', 'sx': '0.865555533', 'sy': '1.014350891', 'sz': '0.823275862', 'shell_width': '14.402844064', 'shell_depth': '8.430344829', 'ground_storey_height': '4.088848442', 'upper_storey_height': '3.154631271', 'storeys': '2', 'door_width': '1.956155504', 'door_height': '2.781350143', 'door_local_x': '0.000000000', 'threshold_x': '3195.614793854', 'threshold_z': '1643.960263977', 'outward_x': '-0.487554924', 'outward_z': '0.873092318'}
PROFILE=['Foyer des petits cultivateurs', 'Foyer des petits cultivateurs', 'occupants partagent herbier et formes', 'foyer_des_petits_cultivateurs', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:rake:seedbox']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
