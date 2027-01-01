"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04039'
SCENE='E04039'
ROW={'origin': 'E04039', 'entrance_id': '104039', 'model': 'Cite11', 'sx': '0.918333344', 'sy': '1.001783371', 'sz': '0.887068996', 'shell_width': '15.281066839', 'shell_depth': '9.083586515', 'ground_storey_height': '3.597404085', 'upper_storey_height': '3.115546284', 'storeys': '3', 'door_width': '2.075433357', 'door_height': '2.746890003', 'door_local_x': '0.000000000', 'threshold_x': '4423.733690338', 'threshold_z': '2152.867126770', 'outward_x': '0.320116985', 'outward_z': '-0.947378022'}
PROFILE=['Atelier des cadres de clochettes', 'Atelier des cadres de clochettes', 'occupants partagent lettres et formes', 'atelier_des_cadres_de_clochettes', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:rack:bell']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
