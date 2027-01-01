"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01602'
SCENE='E01602'
ROW={'origin': 'E01602', 'entrance_id': '101602', 'model': 'Cite10', 'sx': '1.146666669', 'sy': '1.018101931', 'sz': '0.848275850', 'shell_width': '19.080533371', 'shell_depth': '8.686344707', 'ground_storey_height': '4.103968882', 'upper_storey_height': '3.166297004', 'storeys': '2', 'door_width': '2.591466672', 'door_height': '2.791635494', 'door_local_x': '0.000000000', 'threshold_x': '3997.684953613', 'threshold_z': '1671.644292297', 'outward_x': '0.632029285', 'outward_z': '-0.774944503'}
PROFILE=['Atelier des cordelettes de reliure', 'Atelier des cordelettes de reliure', 'occupants partagent formes et lettres', 'atelier_des_cordelettes_de_reliure', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:braidframe:bookrest']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
