"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03778'
SCENE='E03778'
ROW={'origin': 'E03778', 'entrance_id': '103778', 'model': 'Cite7', 'sx': '1.293888832', 'sy': '0.959839523', 'sz': '1.231034479', 'shell_width': '21.530310166', 'shell_depth': '12.605793065', 'ground_storey_height': '3.446783727', 'upper_storey_height': '2.985100916', 'storeys': '3', 'door_width': '2.924188761', 'door_height': '2.631879972', 'door_local_x': '0.000000000', 'threshold_x': '1110.462814922', 'threshold_z': '2113.420795898', 'outward_x': '-0.026525894', 'outward_z': '0.999648127'}
PROFILE=['Remise des époussettes des modèles de pont', 'Remise des époussettes des modèles de pont', 'occupants partagent effets et formes', 'remise_des_époussettes_des_modèles_de_pont', 'effets', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:duster:bridge']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
