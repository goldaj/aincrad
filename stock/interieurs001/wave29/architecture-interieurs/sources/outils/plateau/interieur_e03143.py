"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03143'
SCENE='E03143'
ROW={'origin': 'E03143', 'entrance_id': '103143', 'model': 'Cite0', 'sx': '0.699999992', 'sy': '1.011298895', 'sz': '0.864655181', 'shell_width': '11.647999874', 'shell_depth': '8.854069054', 'ground_storey_height': '3.872263469', 'upper_storey_height': '3.145139563', 'storeys': '2', 'door_width': '1.581999983', 'door_height': '2.772981570', 'door_local_x': '0.000000000', 'threshold_x': '3085.440495605', 'threshold_z': '1973.461482239', 'outward_x': '-0.593980685', 'outward_z': '0.804479301'}
PROFILE=['Cercle des jeux de règles', 'Cercle des jeux de règles', 'occupants partagent jetons et volumes', 'cercle_des_jeux_de_règles', 'jetons', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:gameboard:ledgeropen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
