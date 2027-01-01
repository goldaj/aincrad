"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01072'
SCENE='E01072'
ROW={'origin': 'E01072', 'entrance_id': '101072', 'model': 'Cite0', 'sx': '0.925555542', 'sy': '1.050243139', 'sz': '1.067241410', 'shell_width': '15.401244222', 'shell_depth': '10.928552039', 'ground_storey_height': '4.021380980', 'upper_storey_height': '3.266256163', 'storeys': '2', 'door_width': '2.091755525', 'door_height': '2.879766688', 'door_local_x': '0.000000000', 'threshold_x': '3988.590392761', 'threshold_z': '1545.918009949', 'outward_x': '0.470395939', 'outward_z': '-0.882455472'}
PROFILE=['Foyer des messagers de bois', 'Foyer des messagers de bois', 'occupants partagent carte et lettres', 'foyer_des_messagers_de_bois', 'carte', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:routeboard:quillstand']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
