"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01877'
SCENE='E01877'
ROW={'origin': 'E01877', 'entrance_id': '101877', 'model': 'Cite2', 'sx': '1.031111068', 'sy': '0.991809666', 'sz': '1.162068957', 'shell_width': '17.157688177', 'shell_depth': '11.899586115', 'ground_storey_height': '3.997984764', 'upper_storey_height': '3.084528062', 'storeys': '2', 'door_width': '2.330311014', 'door_height': '2.719542105', 'door_local_x': '0.000000000', 'threshold_x': '3400.812699966', 'threshold_z': '1720.564449463', 'outward_x': '-0.167629139', 'outward_z': '-0.985850126'}
PROFILE=['Foyer des jardiniers cisailleurs', 'Foyer des jardiniers cisailleurs', 'occupants partagent herbier et formes', 'foyer_des_jardiniers_cisailleurs', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:rake:comb']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
