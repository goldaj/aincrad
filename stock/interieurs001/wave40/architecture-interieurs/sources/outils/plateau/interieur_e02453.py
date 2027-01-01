"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02453'
SCENE='E02453'
ROW={'origin': 'E02453', 'entrance_id': '102453', 'model': 'Cite0', 'sx': '1.381111110', 'sy': '1.051424623', 'sz': '0.831034472', 'shell_width': '22.981688865', 'shell_depth': '8.509792991', 'ground_storey_height': '4.025904880', 'upper_storey_height': '3.269930576', 'storeys': '2', 'door_width': '3.121311108', 'door_height': '2.883006315', 'door_local_x': '0.000000000', 'threshold_x': '2503.584276733', 'threshold_z': '1840.367024536', 'outward_x': '0.614422920', 'outward_z': '0.788976853'}
PROFILE=['Bureau des listes de réserves', 'Bureau des listes de réserves', 'occupants partagent lettres et formes', 'bureau_des_listes_de_réserves', 'lettres', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:writingcase:measure']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
