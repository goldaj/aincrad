"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04565'
SCENE='E04565'
ROW={'origin': 'E04565', 'entrance_id': '104565', 'model': 'Cite5', 'sx': '1.387777749', 'sy': '1.010859728', 'sz': '1.257758624', 'shell_width': '23.092621736', 'shell_depth': '12.879448306', 'ground_storey_height': '3.777582803', 'upper_storey_height': '3.143773754', 'storeys': '3', 'door_width': '3.136377712', 'door_height': '2.771777374', 'door_local_x': '0.000000000', 'threshold_x': '3413.442541504', 'threshold_z': '2240.261061401', 'outward_x': '0.641717382', 'outward_z': '-0.766941198'}
PROFILE=['Atelier des écritoires pour reliefs de carrelage', 'Atelier des écritoires pour reliefs de carrelage', 'occupants partagent lettres et formes', 'atelier_des_écritoires_pour_reliefs_de_carrelage', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:writingcase:tilemodel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
