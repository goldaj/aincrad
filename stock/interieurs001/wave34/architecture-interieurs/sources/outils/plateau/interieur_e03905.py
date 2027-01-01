"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03905'
SCENE='E03905'
ROW={'origin': 'E03905', 'entrance_id': '103905', 'model': 'Cite8', 'sx': '1.301666702', 'sy': '1.014158249', 'sz': '1.169827601', 'shell_width': '21.659733923', 'shell_depth': '11.979034631', 'ground_storey_height': '3.883211935', 'upper_storey_height': '3.154032154', 'storeys': '2', 'door_width': '2.941766747', 'door_height': '2.780821918', 'door_local_x': '0.000000000', 'threshold_x': '4029.231429291', 'threshold_z': '2137.157227173', 'outward_x': '-0.313661017', 'outward_z': '0.949535027'}
PROFILE=['Maison des mémoires du foyer', 'Maison des mémoires du foyer', 'occupants partagent souvenirs et volumes', 'maison_des_mémoires_du_foyer', 'souvenirs', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:memorybox:ledgeropen']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
