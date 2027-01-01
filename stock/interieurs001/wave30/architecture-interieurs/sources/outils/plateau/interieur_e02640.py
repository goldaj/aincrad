"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02640'
SCENE='E02640'
ROW={'origin': 'E02640', 'entrance_id': '102640', 'model': 'Cite2', 'sx': '1.058888887', 'sy': '0.986474693', 'sz': '0.989655145', 'shell_width': '17.619911076', 'shell_depth': '10.134068689', 'ground_storey_height': '3.976479487', 'upper_storey_height': '3.067936295', 'storeys': '2', 'door_width': '2.393088884', 'door_height': '2.704913608', 'door_local_x': '0.000000000', 'threshold_x': '3705.992508850', 'threshold_z': '1879.072442932', 'outward_x': '-0.396186589', 'outward_z': '0.918170020'}
PROFILE=['Atelier des petits cadres de tissage', 'Atelier des petits cadres de tissage', 'occupants partagent textile et formes', 'atelier_des_petits_cadres_de_tissage', 'textile', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:braidframe:weavepanel']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
