"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02988'
SCENE='E02988'
ROW={'origin': 'E02988', 'entrance_id': '102988', 'model': 'Cite10', 'sx': '1.034999975', 'sy': '1.024635911', 'sz': '0.970689641', 'shell_width': '17.222399584', 'shell_depth': '9.939861919', 'ground_storey_height': '4.130307357', 'upper_storey_height': '3.186617683', 'storeys': '2', 'door_width': '2.339099944', 'door_height': '2.809551668', 'door_local_x': '0.000000000', 'threshold_x': '2338.400822449', 'threshold_z': '1934.819557495', 'outward_x': '0.487097692', 'outward_z': '-0.873347490'}
PROFILE=['Atelier des petits jardins de pierre', 'Atelier des petits jardins de pierre', 'occupants partagent herbier et formes', 'atelier_des_petits_jardins_de_pierre', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:planter:modelarch']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
