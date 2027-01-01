"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00947'
SCENE='E00947'
ROW={'origin': 'E00947', 'entrance_id': '100947', 'model': 'Cite6', 'sx': '1.202222229', 'sy': '0.950107217', 'sz': '1.009482778', 'shell_width': '20.004977888', 'shell_depth': '10.337103644', 'ground_storey_height': '3.829882191', 'upper_storey_height': '2.954833444', 'storeys': '2', 'door_width': '2.717022237', 'door_height': '2.605193989', 'door_local_x': '0.000000000', 'threshold_x': '3454.292514038', 'threshold_z': '1516.548016052', 'outward_x': '0.536416118', 'outward_z': '-0.843953641'}
PROFILE=['Cercle des pesées des graines', 'Cercle des pesées des graines', 'occupants partagent herbier et formes', 'cercle_des_pesées_des_graines', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:scale:seedbox']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
