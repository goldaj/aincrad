"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01195'
SCENE='E01195'
ROW={'origin': 'E01195', 'entrance_id': '101195', 'model': 'Cite10', 'sx': '0.726666656', 'sy': '0.981258154', 'sz': '1.014655180', 'shell_width': '12.091733157', 'shell_depth': '10.390069044', 'ground_storey_height': '3.955451618', 'upper_storey_height': '3.051712859', 'storeys': '2', 'door_width': '1.642266643', 'door_height': '2.690609858', 'door_local_x': '0.000000000', 'threshold_x': '1996.441168213', 'threshold_z': '1579.886309204', 'outward_x': '0.518027010', 'outward_z': '-0.855364260'}
PROFILE=['Foyer des jardiniers de guildes', 'Foyer des jardiniers de guildes', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_guildes', 'herbier', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:rake:ledgeropen']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
