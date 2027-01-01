"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00182'
SCENE='E00182'
ROW={'origin': 'E00182', 'entrance_id': '100182', 'model': 'Cite10', 'sx': '1.343333288', 'sy': '1.027476311', 'sz': '0.842241374', 'shell_width': '22.353065920', 'shell_depth': '8.624551672', 'ground_storey_height': '4.141757009', 'upper_storey_height': '3.195451326', 'storeys': '2', 'door_width': '3.035933232', 'door_height': '2.817340044', 'door_local_x': '0.000000000', 'threshold_x': '2488.232223816', 'threshold_z': '1287.399457092', 'outward_x': '-0.498033785', 'outward_z': '0.867157627'}
PROFILE=['Atelier des pinceaux et peignes', 'Atelier des pinceaux et peignes', 'occupants partagent graphique et formes', 'atelier_des_pinceaux_et_peignes', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:comb:pigmenttray']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
