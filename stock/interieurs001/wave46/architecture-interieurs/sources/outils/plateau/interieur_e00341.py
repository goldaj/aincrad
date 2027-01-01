"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00341'
SCENE='E00341'
ROW={'origin': 'E00341', 'entrance_id': '100341', 'model': 'Cite4', 'sx': '0.909444438', 'sy': '1.042892098', 'sz': '1.096551743', 'shell_width': '15.133155449', 'shell_depth': '11.228689852', 'ground_storey_height': '3.993233845', 'upper_storey_height': '3.243394426', 'storeys': '2', 'door_width': '2.055344430', 'door_height': '2.859610134', 'door_local_x': '0.000000000', 'threshold_x': '2940.088580017', 'threshold_z': '1339.491611328', 'outward_x': '-0.586230947', 'outward_z': '-0.810143985'}
PROFILE=["Atelier des maquettes d'escaliers", "Atelier des maquettes d'escaliers", 'occupants partagent formes et graphique', "atelier_des_maquettes_d'escaliers", 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:modelarch:top']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
