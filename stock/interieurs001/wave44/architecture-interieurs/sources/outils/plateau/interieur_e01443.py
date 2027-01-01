"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01443'
SCENE='E01443'
ROW={'origin': 'E01443', 'entrance_id': '101443', 'model': 'Cite4', 'sx': '1.126666682', 'sy': '1.013562799', 'sz': '1.079310334', 'shell_width': '18.747733590', 'shell_depth': '11.052137818', 'ground_storey_height': '3.880931955', 'upper_storey_height': '3.152180303', 'storeys': '2', 'door_width': '2.546266701', 'door_height': '2.779189193', 'door_local_x': '0.000000000', 'threshold_x': '3134.562637939', 'threshold_z': '1646.400712280', 'outward_x': '-0.531546420', 'outward_z': '0.847029163'}
PROFILE=['Atelier des boîtes à flacons', 'Atelier des boîtes à flacons', 'occupants partagent formes et graphique', 'atelier_des_boîtes_à_flacons', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bottle:memorybox']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
