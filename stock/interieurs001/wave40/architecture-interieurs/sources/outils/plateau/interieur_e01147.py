"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01147'
SCENE='E01147'
ROW={'origin': 'E01147', 'entrance_id': '101147', 'model': 'Cite8', 'sx': '1.157777787', 'sy': '1.074214697', 'sz': '1.160344841', 'shell_width': '19.265422379', 'shell_depth': '11.881931177', 'ground_storey_height': '4.113168074', 'upper_storey_height': '3.340807707', 'storeys': '2', 'door_width': '2.616577799', 'door_height': '2.945496699', 'door_local_x': '0.000000000', 'threshold_x': '4119.879644165', 'threshold_z': '1575.911151123', 'outward_x': '-0.461284089', 'outward_z': '0.887252495'}
PROFILE=['Atelier des contenants de voyage', 'Atelier des contenants de voyage', 'occupants partagent formes et lettres', 'atelier_des_contenants_de_voyage', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:bottle:writingcase']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
