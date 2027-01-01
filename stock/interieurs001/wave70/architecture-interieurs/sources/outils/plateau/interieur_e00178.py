"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00178'
SCENE='E00178'
ROW={'origin': 'E00178', 'entrance_id': '100178', 'model': 'Cite5', 'sx': '1.151666665', 'sy': '1.092713714', 'sz': '1.022413802', 'shell_width': '19.163733313', 'shell_depth': '10.469517331', 'ground_storey_height': '4.083471148', 'upper_storey_height': '3.398339649', 'storeys': '3', 'door_width': '2.602766664', 'door_height': '2.996221003', 'door_local_x': '0.000000000', 'threshold_x': '2124.352290955', 'threshold_z': '1286.015246277', 'outward_x': '-0.568848996', 'outward_z': '0.822441986'}
PROFILE=['Cabinet de comptage des cloches de cérémonie', 'Cabinet de comptage des cloches de cérémonie', 'occupants partagent lettres et formes', 'cabinet_de_comptage_des_cloches_de_cérémonie', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:bell:scale']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
