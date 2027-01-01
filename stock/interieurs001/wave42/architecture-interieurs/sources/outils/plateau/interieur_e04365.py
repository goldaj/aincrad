"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04365'
SCENE='E04365'
ROW={'origin': 'E04365', 'entrance_id': '104365', 'model': 'Cite2', 'sx': '1.122777801', 'sy': '0.950189471', 'sz': '1.143965493', 'shell_width': '18.683022608', 'shell_depth': '11.714206651', 'ground_storey_height': '3.830213759', 'upper_storey_height': '2.955089256', 'storeys': '2', 'door_width': '2.537477830', 'door_height': '2.605419530', 'door_local_x': '0.000000000', 'threshold_x': '3307.728645325', 'threshold_z': '2217.472463379', 'outward_x': '-0.333148694', 'outward_z': '0.942874301'}
PROFILE=['Atelier des semis de balcon', 'Atelier des semis de balcon', 'occupants partagent herbier et formes', 'atelier_des_semis_de_balcon', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:seedbox:planter']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
