"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1260'
SCENE='L1260'
ROW={'origin': 'L1260', 'entrance_id': '301260', 'model': 'Logette1', 'sx': '1.539218545', 'sy': '0.964500010', 'sz': '1.523287177', 'shell_width': '14.357830587', 'shell_depth': '9.602802364', 'ground_storey_height': '3.905260541', 'upper_storey_height': '3.193459533', 'storeys': '2', 'door_width': '2.841397434', 'door_height': '2.774866529', 'door_local_x': '-4.628430165', 'threshold_x': '2545.918588591', 'threshold_z': '3945.468518150', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Foyer de la table des affaires', 'Foyer de la table des affaires', 'voyageur organise fermoirs et objets de repos', 'traveler_desk', 'sacs', 'effets', 'volumes', '574b41', '988776', '9a7567', 'e3dac6', '463b33', 'framed:clasp:bookrest']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
