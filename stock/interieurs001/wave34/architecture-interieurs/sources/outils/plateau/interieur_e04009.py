"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04009'
SCENE='E04009'
ROW={'origin': 'E04009', 'entrance_id': '104009', 'model': 'Cite1', 'sx': '1.343333353', 'sy': '1.069221258', 'sz': '1.126724135', 'shell_width': '22.353067001', 'shell_depth': '11.537655144', 'ground_storey_height': '3.995679842', 'upper_storey_height': '3.325278113', 'storeys': '3', 'door_width': '3.035933379', 'door_height': '2.931804690', 'door_local_x': '0.000000000', 'threshold_x': '2783.741778564', 'threshold_z': '2156.794390564', 'outward_x': '0.593137880', 'outward_z': '0.805100898'}
PROFILE=['Atelier des jardiniers soigneux', 'Atelier des jardiniers soigneux', 'occupants partagent herbier et formes', 'atelier_des_jardiniers_soigneux', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:rake:planter']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
