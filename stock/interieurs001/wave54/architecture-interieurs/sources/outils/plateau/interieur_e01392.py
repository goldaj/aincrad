"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01392'
SCENE='E01392'
ROW={'origin': 'E01392', 'entrance_id': '101392', 'model': 'Cite9', 'sx': '0.972222227', 'sy': '1.022276044', 'sz': '0.851724159', 'shell_width': '16.177777866', 'shell_depth': '8.721655389', 'ground_storey_height': '3.820245576', 'upper_storey_height': '3.179278497', 'storeys': '3', 'door_width': '2.197222234', 'door_height': '2.803080912', 'door_local_x': '0.000000000', 'threshold_x': '3584.412285156', 'threshold_z': '1633.752171631', 'outward_x': '0.211495383', 'outward_z': '0.977378997'}
PROFILE=['Bureau des pesées des teintures', 'Bureau des pesées des teintures', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_teintures', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:scale:pigmenttray']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
