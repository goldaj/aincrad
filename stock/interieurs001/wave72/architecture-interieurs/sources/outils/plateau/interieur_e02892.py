"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02892'
SCENE='E02892'
ROW={'origin': 'E02892', 'entrance_id': '102892', 'model': 'Cite0', 'sx': '1.054444430', 'sy': '1.058589816', 'sz': '1.227586222', 'shell_width': '17.545955323', 'shell_depth': '12.570482917', 'ground_storey_height': '4.053340406', 'upper_storey_height': '3.292214328', 'storeys': '2', 'door_width': '2.383044413', 'door_height': '2.902653276', 'door_local_x': '0.000000000', 'threshold_x': '1369.892611694', 'threshold_z': '1923.587245483', 'outward_x': '-0.685310122', 'outward_z': '0.728251356'}
PROFILE=['Atelier des peignes pour entrelacs de boiserie', 'Atelier des peignes pour entrelacs de boiserie', 'occupants partagent formes et graphique', 'atelier_des_peignes_pour_entrelacs_de_boiserie', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:comb:moulding']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
