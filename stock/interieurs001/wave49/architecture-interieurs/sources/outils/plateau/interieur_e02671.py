"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02671'
SCENE='E02671'
ROW={'origin': 'E02671', 'entrance_id': '102671', 'model': 'Cite1', 'sx': '0.717777803', 'sy': '1.071497679', 'sz': '1.184482812', 'shell_width': '11.943822643', 'shell_depth': '12.129103998', 'ground_storey_height': '4.004186826', 'upper_storey_height': '3.332357781', 'storeys': '3', 'door_width': '1.622177835', 'door_height': '2.938046635', 'door_local_x': '0.000000000', 'threshold_x': '2437.433993378', 'threshold_z': '1885.327376709', 'outward_x': '0.094629576', 'outward_z': '0.995512553'}
PROFILE=["Atelier des fioles d'enseignement", "Atelier des fioles d'enseignement", 'occupants partagent formes et lettres', "atelier_des_fioles_d'enseignement", 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bottle:bookrest']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
